from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import uuid
import json
import time
import threading
import random
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from data.foods import recommend_foods, get_all_foods, KEYWORD_ALIASES, CATEGORY_TRAITS, SUBCATEGORY_TRAITS
from db import create_room, get_room, update_room, cleanup_old_rooms

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'jummecchu-secret-key-2024')
CORS(app)

KAKAO_API_KEY = os.environ.get('KAKAO_API_KEY', '')


def _cleanup_loop():
    while True:
        time.sleep(3600)
        cleanup_old_rooms()

threading.Thread(target=_cleanup_loop, daemon=True).start()


# ===== 페이지 라우트 =====

@app.route('/')
def index():
    return render_template('index.html')


@app.route('/room/<room_id>')
def room(room_id):
    return render_template('room.html', room_id=room_id)


# ===== API =====

@app.route('/api/rooms', methods=['POST'])
def api_create_room():
    data = request.get_json()
    host_name = (data.get('host_name') or '방장').strip() or '방장'
    room_id = str(uuid.uuid4())[:8].upper()
    create_room(room_id, host_name)
    return jsonify({'room_id': room_id, 'success': True})


@app.route('/api/rooms/<room_id>', methods=['GET'])
def api_get_room(room_id):
    room = get_room(room_id)
    if not room:
        return jsonify({'error': '방을 찾을 수 없습니다.'}), 404
    return jsonify(room)


@app.route('/api/rooms/<room_id>/join', methods=['POST'])
def api_join_room(room_id):
    data = request.get_json()
    user_name = (data.get('user_name') or '').strip()
    if not user_name:
        return jsonify({'error': '이름을 입력해주세요.'}), 400

    room = get_room(room_id)
    if not room:
        return jsonify({'error': '방을 찾을 수 없습니다.'}), 404

    user_id = str(uuid.uuid4())[:8]
    users = room['users']
    users[user_id] = {
        'id': user_id,
        'name': user_name,
        'dislikes': [],
        'submitted': False,
        'joined_at': time.time(),
    }
    update_room(room_id, users=users)
    return jsonify({'user_id': user_id, 'success': True})


@app.route('/api/rooms/<room_id>/dislikes', methods=['POST'])
def api_submit_dislikes(room_id):
    data = request.get_json()
    user_id = data.get('user_id', '')
    dislikes = data.get('dislikes', [])

    room = get_room(room_id)
    if not room:
        return jsonify({'error': '방을 찾을 수 없습니다.'}), 404

    user = room['users'].get(user_id)
    if not user:
        return jsonify({'error': '사용자를 찾을 수 없습니다.'}), 404

    user['dislikes'] = [d.strip() for d in dislikes if d.strip()]
    user['submitted'] = True

    all_submitted = all(u['submitted'] for u in room['users'].values())
    if all_submitted and room['status'] == 'waiting':
        all_dislikes = []
        for u in room['users'].values():
            all_dislikes.extend(u['dislikes'])
        recommendations = recommend_foods(all_dislikes, count=3)
        room = update_room(room_id, users=room['users'], status='done', recommendations=recommendations)
    else:
        room = update_room(room_id, users=room['users'])

    return jsonify({'success': True, 'status': room['status'], 'room': room})


@app.route('/api/rooms/<room_id>/recommend', methods=['POST'])
def api_force_recommend(room_id):
    room = get_room(room_id)
    if not room:
        return jsonify({'error': '방을 찾을 수 없습니다.'}), 404

    all_dislikes = []
    for u in room['users'].values():
        all_dislikes.extend(u['dislikes'])

    recommendations = recommend_foods(all_dislikes, count=3)
    room = update_room(room_id, status='done', recommendations=recommendations)
    return jsonify({'success': True, 'room': room})


@app.route('/api/rooms/<room_id>/restaurants', methods=['POST'])
def api_get_restaurants(room_id):
    data = request.get_json()
    location = (data.get('location') or '').strip()
    food_names = data.get('food_names', [])

    if not location:
        return jsonify({'error': '위치를 입력해주세요.'}), 400

    if not KAKAO_API_KEY:
        mock_results = []
        for food_name in food_names[:3]:
            mock_results.append({
                'food': food_name,
                'restaurants': [
                    {'name': f'{food_name} 맛집', 'address': f'{location} 근처', 'phone': '', 'distance': f'{random.randint(100,500)}m', 'url': ''},
                    {'name': f'{food_name} 전문점', 'address': f'{location} 인근', 'phone': '', 'distance': f'{random.randint(100,500)}m', 'url': ''},
                ]
            })
        return jsonify({'results': mock_results, 'is_mock': True})

    import urllib.request, urllib.parse

    results = []
    for food_name in food_names[:3]:
        query = urllib.parse.quote(f'{location} {food_name}')
        url = f'https://dapi.kakao.com/v2/local/search/keyword.json?query={query}&radius=500&category_group_code=FD6&size=3'
        req = urllib.request.Request(url)
        req.add_header('Authorization', f'KakaoAK {KAKAO_API_KEY}')
        try:
            with urllib.request.urlopen(req, timeout=5) as resp:
                docs = json.loads(resp.read().decode())['documents']
                results.append({'food': food_name, 'restaurants': [
                    {'name': d['place_name'], 'address': d.get('road_address_name') or d['address_name'],
                     'phone': d.get('phone', ''), 'distance': f"{d.get('distance','?')}m", 'url': d.get('place_url', '')}
                    for d in docs
                ]})
        except Exception as e:
            results.append({'food': food_name, 'restaurants': [], 'error': str(e)})

    return jsonify({'results': results, 'is_mock': False})


@app.route('/api/foods/search', methods=['GET'])
def api_search_foods():
    q = request.args.get('q', '').strip().lower()
    if not q:
        return jsonify([])

    matches = set()

    # 특성 키워드 자동완성
    all_trait_kw = set()
    for traits in CATEGORY_TRAITS.values():
        all_trait_kw.update(t for t in traits if not t.endswith('가능'))
    for traits in SUBCATEGORY_TRAITS.values():
        all_trait_kw.update(t for t in traits if not t.endswith('가능'))
    all_trait_kw.update(KEYWORD_ALIASES.keys())
    for kw in all_trait_kw:
        if q in kw.lower():
            matches.add(kw)

    # 음식명/카테고리/태그
    for food in get_all_foods():
        if q in food['name'].lower():
            matches.add(food['name'])
        if q in food['category'].lower():
            matches.add(food['category'])
        if q in food['subcategory'].lower():
            matches.add(food['subcategory'])
        for tag in food['tags']:
            if q in tag.lower():
                matches.add(tag)

    return jsonify(sorted(matches)[:20])


if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5001))
    app.run(debug=False, port=port, host='0.0.0.0')
