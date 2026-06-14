async function createRoom() {
    const hostName = document.getElementById('hostName').value.trim();
    if (!hostName) {
        document.getElementById('hostName').focus();
        shakeInput('hostName');
        return;
    }

    const btn = document.querySelector('.create-btn');
    btn.disabled = true;
    btn.innerHTML = '<span class="btn-emoji">⏳</span> 방 만드는 중...';

    try {
        const res = await fetch('/api/rooms', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ host_name: hostName }),
        });
        const data = await res.json();

        if (data.success) {
            // 방장 정보 저장
            sessionStorage.setItem(`room_${data.room_id}_user_name`, hostName);
            sessionStorage.setItem(`room_${data.room_id}_is_host`, 'true');
            window.location.href = `/room/${data.room_id}`;
        } else {
            showError(data.error || '오류가 발생했습니다.');
        }
    } catch (e) {
        showError('서버에 연결할 수 없습니다. 잠시 후 다시 시도해주세요.');
    } finally {
        btn.disabled = false;
        btn.innerHTML = '<span class="btn-emoji">🚀</span> 방 만들기';
    }
}

function shakeInput(id) {
    const el = document.getElementById(id);
    el.style.animation = 'none';
    el.offsetHeight;
    el.style.animation = 'shake 0.4s ease';
}

function showError(msg) {
    document.getElementById('errorMsg').textContent = msg;
    document.getElementById('errorModal').classList.remove('hidden');
}

function closeModal() {
    document.getElementById('errorModal').classList.add('hidden');
}

// Enter 키
document.getElementById('hostName').addEventListener('keydown', (e) => {
    if (e.key === 'Enter') createRoom();
});

// shake animation
const style = document.createElement('style');
style.textContent = `
@keyframes shake {
  0%, 100% { transform: translateX(0); }
  25% { transform: translateX(-8px); }
  75% { transform: translateX(8px); }
}
`;
document.head.appendChild(style);
