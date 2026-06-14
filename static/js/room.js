// ======== 상태 ========
let userId = null;
let isHost = false;
let dislikes = [];
let pollInterval = null;
let roomData = null;
let submitted = false;

const FOOD_EMOJIS = {
    '한식': '🍚', '중식': '🥢', '일식': '🍱', '양식': '🍝',
    '치킨': '🍗', '패스트푸드': '🍔', '동남아': '🍜', '멕시칸': '🌮',
    '아메리칸': '🥩', '채식': '🥗', '분식': '🥡', '퓨전': '✨',
    '간편식': '🧆',
};

const AVATAR_COLORS = ['avatar-0','avatar-1','avatar-2','avatar-3','avatar-4','avatar-5','avatar-6','avatar-7'];

// ======== 초기화 ========
window.addEventListener('load', () => {
    document.getElementById('displayRoomId').textContent = ROOM_ID;

    const savedUserId = sessionStorage.getItem(`room_${ROOM_ID}_user_id`);
    const savedName = sessionStorage.getItem(`room_${ROOM_ID}_user_name`);
    const savedHost = sessionStorage.getItem(`room_${ROOM_ID}_is_host`);

    if (savedUserId && savedName) {
        userId = savedUserId;
        isHost = savedHost === 'true';
        showWaiting();
    } else if (savedName && savedHost === 'true') {
        // 방장 - 자동 참여
        joinRoomAs(savedName, true);
    } else {
        showScreen('joinScreen');
    }

    document.getElementById('shareUrl').value = window.location.href;
});

// ======== 화면 전환 ========
function showScreen(id) {
    document.querySelectorAll('.screen').forEach(s => s.classList.add('hidden'));
    document.getElementById(id).classList.remove('hidden');
}

async function joinRoom() {
    const name = document.getElementById('joinName').value.trim();
    if (!name) {
        document.getElementById('joinName').focus();
        return;
    }
    await joinRoomAs(name, false);
}

async function joinRoomAs(name, host) {
    try {
        const res = await fetch(`/api/rooms/${ROOM_ID}/join`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ user_name: name }),
        });
        const data = await res.json();

        if (data.success) {
            userId = data.user_id;
            isHost = host;
            sessionStorage.setItem(`room_${ROOM_ID}_user_id`, userId);
            sessionStorage.setItem(`room_${ROOM_ID}_user_name`, name);
            showWaiting();
        } else {
            alert(data.error || '오류가 발생했습니다.');
        }
    } catch (e) {
        alert('서버에 연결할 수 없습니다.');
    }
}

function showWaiting() {
    showScreen('waitingScreen');
    if (isHost) {
        document.getElementById('hostControls').classList.remove('hidden');
    }
    startPolling();
    setupAutocomplete();
}

// ======== 폴링 ========
function startPolling() {
    fetchRoomState();
    pollInterval = setInterval(fetchRoomState, 2000);
}

async function fetchRoomState() {
    try {
        const res = await fetch(`/api/rooms/${ROOM_ID}`);
        const data = await res.json();

        if (data.error) {
            clearInterval(pollInterval);
            return;
        }

        roomData = data;
        updateUserList(data.users);

        if (data.status === 'done') {
            clearInterval(pollInterval);
            showResult(data);
        }
    } catch (e) {
        // 일시적 오류는 무시
    }
}

function updateUserList(users) {
    const list = document.getElementById('userList');
    const userArr = Object.values(users);
    list.innerHTML = '';

    userArr.forEach((user, i) => {
        const colorClass = AVATAR_COLORS[i % AVATAR_COLORS.length];
        const initial = user.name.charAt(0).toUpperCase();
        const isMe = user.id === userId;

        const item = document.createElement('div');
        item.className = `user-item${user.submitted ? ' submitted' : ''}`;
        item.innerHTML = `
            <div class="user-avatar ${colorClass}">${initial}</div>
            <div class="user-info">
                <div class="user-name">${user.name}${isMe ? ' <span style="color:var(--primary);font-size:0.75rem">(나)</span>' : ''}</div>
                <div class="user-status">${user.submitted ? `싫은 것 ${user.dislikes.length}개 입력` : '입력 중...'}</div>
            </div>
            <div class="user-check">${user.submitted ? '✅' : '⏳'}</div>
        `;
        list.appendChild(item);
    });
}

// ======== 싫어하는 음식 입력 ========
function addDislike(value) {
    const input = document.getElementById('dislikeInput');
    const text = (value || input.value).trim();
    if (!text) return;
    if (dislikes.includes(text)) {
        input.value = '';
        return;
    }
    dislikes.push(text);
    renderTags();
    input.value = '';
    document.getElementById('autocompleteDropdown').classList.add('hidden');
}

function addExampleDislike(text) {
    if (!dislikes.includes(text)) {
        dislikes.push(text);
        renderTags();
    }
}

function removeDislike(text) {
    dislikes = dislikes.filter(d => d !== text);
    renderTags();
}

function renderTags() {
    const container = document.getElementById('dislikeTags');
    container.innerHTML = '';
    dislikes.forEach(d => {
        const tag = document.createElement('div');
        tag.className = 'dislike-tag';
        tag.innerHTML = `
            <span>${d}</span>
            <button class="tag-remove" onclick="removeDislike('${d.replace(/'/g, "\\'")}')">✕</button>
        `;
        container.appendChild(tag);
    });
}

async function submitDislikes() {
    if (submitted) return;

    const btn = document.getElementById('submitBtn');
    btn.disabled = true;
    btn.textContent = '제출 중...';

    try {
        const res = await fetch(`/api/rooms/${ROOM_ID}/dislikes`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ user_id: userId, dislikes }),
        });
        const data = await res.json();

        if (data.success) {
            submitted = true;
            document.getElementById('submitBtn').classList.add('hidden');
            document.getElementById('submittedMessage').classList.remove('hidden');

            if (data.status === 'done') {
                clearInterval(pollInterval);
                showResult(data.room);
            }
        } else {
            alert(data.error || '오류가 발생했습니다.');
            btn.disabled = false;
            btn.textContent = '✅ 제출하기';
        }
    } catch (e) {
        alert('서버에 연결할 수 없습니다.');
        btn.disabled = false;
        btn.textContent = '✅ 제출하기';
    }
}

async function forceRecommend() {
    const btn = document.querySelector('.force-btn');
    btn.disabled = true;
    btn.textContent = '추천 중...';

    try {
        const res = await fetch(`/api/rooms/${ROOM_ID}/recommend`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ user_id: userId }),
        });
        const data = await res.json();
        if (data.success) {
            clearInterval(pollInterval);
            showResult(data.room);
        }
    } catch (e) {
        alert('오류가 발생했습니다.');
        btn.disabled = false;
        btn.textContent = '⚡ 지금 바로 추천받기';
    }
}

// ======== 결과 화면 ========
function showResult(room) {
    showScreen('resultScreen');
    roomData = room;

    // 참여자 요약
    const users = Object.values(room.users);
    const summary = document.getElementById('participantsSummary');
    summary.innerHTML = users.map((u, i) => `
        <div class="participant-chip">
            <span class="user-avatar ${AVATAR_COLORS[i % AVATAR_COLORS.length]}" style="width:24px;height:24px;font-size:0.7rem;border-radius:50%;display:inline-flex;align-items:center;justify-content:center;color:white;font-weight:700">${u.name.charAt(0)}</span>
            <span style="font-size:0.82rem;font-weight:600">${u.name}</span>
        </div>
    `).join('');

    // 추천 메뉴 렌더
    const grid = document.getElementById('recommendationsGrid');
    const ranks = ['rank-1', 'rank-2', 'rank-3'];
    const rankLabels = ['🥇 1순위', '🥈 2순위', '🥉 3순위'];

    grid.innerHTML = room.recommendations.map((food, i) => {
        const emoji = FOOD_EMOJIS[food.category] || '🍽️';
        const tags = food.tags.slice(0, 4);
        return `
            <div class="rec-card">
                <div class="rec-rank ${ranks[i]}">${rankLabels[i]}</div>
                <div class="rec-body">
                    <div class="rec-emoji">${emoji}</div>
                    <div class="rec-name">${food.name}</div>
                    <div class="rec-category">${food.category} · ${food.subcategory}</div>
                    <div class="rec-tags">
                        ${tags.map(t => `<span class="rec-tag">${t}</span>`).join('')}
                    </div>
                </div>
            </div>
        `;
    }).join('');

    // 결과 화면으로 스크롤
    window.scrollTo({ top: 0, behavior: 'smooth' });
}

async function retryRecommend() {
    if (!roomData) return;

    const allDislikes = Object.values(roomData.users).flatMap(u => u.dislikes);

    showLoading();
    try {
        const res = await fetch(`/api/rooms/${ROOM_ID}/recommend`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ user_id: userId }),
        });
        const data = await res.json();
        hideLoading();
        if (data.success) {
            showResult(data.room);
        }
    } catch (e) {
        hideLoading();
        alert('오류가 발생했습니다.');
    }
}

// ======== 식당 검색 ========
async function searchRestaurants() {
    const location = document.getElementById('locationInput').value.trim();
    if (!location) {
        document.getElementById('locationInput').focus();
        return;
    }

    if (!roomData || !roomData.recommendations.length) return;

    const btn = document.querySelector('.location-btn');
    btn.disabled = true;
    btn.textContent = '검색 중...';

    const foodNames = roomData.recommendations.map(r => r.name);

    try {
        const res = await fetch(`/api/rooms/${ROOM_ID}/restaurants`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ location, food_names: foodNames }),
        });
        const data = await res.json();
        renderRestaurants(data, location);
    } catch (e) {
        alert('식당 검색 중 오류가 발생했습니다.');
    } finally {
        btn.disabled = false;
        btn.textContent = '🔍 검색';
    }
}

function renderRestaurants(data, location) {
    const container = document.getElementById('restaurantResults');
    container.classList.remove('hidden');
    container.innerHTML = '';

    if (data.is_mock) {
        container.innerHTML = `
            <div class="mock-notice">
                ⚠️ <span>카카오 API 키가 설정되지 않아 예시 데이터를 보여드립니다.<br>실제 서비스에서는 <strong>${location}</strong> 근처 500m 식당을 실시간으로 검색합니다.</span>
            </div>
        `;
    }

    if (!data.results || data.results.length === 0) {
        container.innerHTML += '<p style="color:var(--text-light);text-align:center;padding:20px">검색 결과가 없습니다.</p>';
        return;
    }

    data.results.forEach(group => {
        if (!group.restaurants || group.restaurants.length === 0) return;

        const groupEl = document.createElement('div');
        groupEl.className = 'restaurant-group';
        groupEl.innerHTML = `<div class="restaurant-group-title">🍴 ${group.food} 식당 (${location} 근처)</div>`;

        group.restaurants.forEach(r => {
            const item = document.createElement('div');
            item.className = 'restaurant-item';
            item.innerHTML = `
                <div class="restaurant-emoji">🏪</div>
                <div class="restaurant-info">
                    <div class="restaurant-name">${r.name}</div>
                    <div class="restaurant-addr">${r.address}</div>
                    <div class="restaurant-meta">
                        <span class="restaurant-distance">📍 ${r.distance}</span>
                        ${r.phone ? `<span class="restaurant-phone">📞 ${r.phone}</span>` : ''}
                    </div>
                </div>
                ${r.url ? `<a href="${r.url}" target="_blank" class="restaurant-link">지도보기</a>` : ''}
            `;
            groupEl.appendChild(item);
        });

        container.appendChild(groupEl);
    });
}

// ======== 공유 ========
function copyLink() {
    const url = window.location.href;
    navigator.clipboard.writeText(url).then(() => {
        const btn = document.querySelector('.copy-btn');
        const orig = btn.textContent;
        btn.textContent = '복사됨!';
        btn.style.background = 'var(--success)';
        setTimeout(() => {
            btn.textContent = orig;
            btn.style.background = '';
        }, 2000);
    });
}

function shareLink() {
    const url = window.location.href;
    if (navigator.share) {
        navigator.share({
            title: '점메추 - 오늘 점심 추천 결과',
            text: `팀 점심 메뉴가 결정됐어요! 확인해보세요 🍽️`,
            url,
        });
    } else {
        navigator.clipboard.writeText(url).then(() => showToast('링크가 복사되었습니다!'));
    }
}

function shareKakao() {
    // 카카오 SDK 없이 웹 공유로 대체
    const url = encodeURIComponent(window.location.href);
    const text = encodeURIComponent('팀 점심 메뉴 추천 결과를 확인해보세요! 🍽️');
    // 카카오 링크 공유 (SDK 없이 URL scheme)
    window.open(`https://sharer.kakao.com/talk/friends/picker/link?url=${url}`, '_blank', 'width=500,height=600');
}

async function saveImage() {
    const btn = document.querySelector('.image-btn');
    btn.disabled = true;
    btn.textContent = '저장 중...';

    try {
        const card = document.getElementById('resultCard');
        const canvas = await html2canvas(card, {
            scale: 2,
            useCORS: true,
            backgroundColor: '#ffffff',
        });

        const link = document.createElement('a');
        link.download = `점메추_${new Date().toLocaleDateString('ko-KR').replace(/\./g, '').replace(/ /g, '')}.png`;
        link.href = canvas.toDataURL('image/png');
        link.click();

        showToast('이미지가 저장되었습니다! 📷');
    } catch (e) {
        alert('이미지 저장 중 오류가 발생했습니다.');
    } finally {
        btn.disabled = false;
        btn.textContent = '📷 이미지 저장';
    }
}

function showToast(msg) {
    const toast = document.getElementById('saveToast');
    toast.textContent = msg;
    toast.classList.remove('hidden');
    setTimeout(() => toast.classList.add('hidden'), 3000);
}

// ======== 자동완성 ========
let autocompleteTimeout = null;

function setupAutocomplete() {
    const input = document.getElementById('dislikeInput');
    const dropdown = document.getElementById('autocompleteDropdown');

    input.addEventListener('input', () => {
        clearTimeout(autocompleteTimeout);
        const q = input.value.trim();
        if (q.length < 1) {
            dropdown.classList.add('hidden');
            return;
        }
        autocompleteTimeout = setTimeout(() => fetchAutocomplete(q), 200);
    });

    input.addEventListener('keydown', (e) => {
        if (e.key === 'Enter') {
            e.preventDefault();
            const active = dropdown.querySelector('.autocomplete-item.active');
            if (active) {
                addDislike(active.textContent);
            } else {
                addDislike();
            }
            dropdown.classList.add('hidden');
        }
        if (e.key === 'ArrowDown') {
            navigateDropdown(1);
        }
        if (e.key === 'ArrowUp') {
            navigateDropdown(-1);
        }
        if (e.key === 'Escape') {
            dropdown.classList.add('hidden');
        }
    });

    document.addEventListener('click', (e) => {
        if (!e.target.closest('.autocomplete-wrapper')) {
            dropdown.classList.add('hidden');
        }
    });
}

function navigateDropdown(dir) {
    const items = document.querySelectorAll('.autocomplete-item');
    if (!items.length) return;
    const active = document.querySelector('.autocomplete-item.active');
    let idx = -1;
    items.forEach((item, i) => { if (item === active) idx = i; });
    if (active) active.classList.remove('active');
    idx = (idx + dir + items.length) % items.length;
    items[idx].classList.add('active');
}

async function fetchAutocomplete(q) {
    try {
        const res = await fetch(`/api/foods/search?q=${encodeURIComponent(q)}`);
        const items = await res.json();
        renderAutocomplete(items);
    } catch (e) {}
}

function renderAutocomplete(items) {
    const dropdown = document.getElementById('autocompleteDropdown');
    if (!items.length) {
        dropdown.classList.add('hidden');
        return;
    }
    dropdown.innerHTML = '';
    items.slice(0, 10).forEach(item => {
        const el = document.createElement('div');
        el.className = 'autocomplete-item';
        el.textContent = item;
        el.addEventListener('click', () => {
            addDislike(item);
            dropdown.classList.add('hidden');
        });
        dropdown.appendChild(el);
    });
    dropdown.classList.remove('hidden');
}

// ======== 로딩 ========
function showLoading() {
    const el = document.createElement('div');
    el.id = 'loadingOverlay';
    el.className = 'loading-overlay';
    el.innerHTML = '<div class="loading-spinner"></div><p class="loading-text">추천 메뉴를 찾는 중...</p>';
    document.body.appendChild(el);
}

function hideLoading() {
    const el = document.getElementById('loadingOverlay');
    if (el) el.remove();
}

// Enter로 방 참여
document.addEventListener('DOMContentLoaded', () => {
    const joinInput = document.getElementById('joinName');
    if (joinInput) {
        joinInput.addEventListener('keydown', (e) => {
            if (e.key === 'Enter') joinRoom();
        });
    }
});
