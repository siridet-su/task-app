const API_URL = '/api/items';

// โหลดข้อมูล (Read)
async function fetchTasks() {
    const res = await fetch(API_URL);
    const tasks = await res.json();
    const list = document.getElementById('taskList');
    list.innerHTML = '';
    
    tasks.forEach(task => {
        const li = document.createElement('li');
        li.innerHTML = `
            <div>
                <strong>${task.title}</strong><br>
                <small>${task.detail}</small>
            </div>
            <div class="actions">
                <button class="btn-edit" onclick="updateTask(${task.id}, '${task.title}', '${task.detail}')">แก้ไข</button>
                <button class="btn-delete" onclick="deleteTask(${task.id})">ลบ</button>
            </div>
        `;
        list.appendChild(li);
    });
}

// เพิ่มข้อมูล (Create)
document.getElementById('taskForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    const title = document.getElementById('title').value;
    const detail = document.getElementById('detail').value;

    await fetch(API_URL, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ title, detail })
    });

    document.getElementById('taskForm').reset();
    fetchTasks();
});

// แก้ไขข้อมูล (Update) - ใช้ prompt ง่ายๆ
async function updateTask(id, oldTitle, oldDetail) {
    const newTitle = prompt("แก้ไขหัวข้อ:", oldTitle);
    const newDetail = prompt("แก้ไขรายละเอียด:", oldDetail);

    if (newTitle !== null) {
        await fetch(`${API_URL}/${id}`, {
            method: 'PUT',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ title: newTitle, detail: newDetail })
        });
        fetchTasks();
    }
}

// ลบข้อมูล (Delete)
async function deleteTask(id) {
    if (confirm("แน่ใจหรือไม่ว่าจะลบรายการนี้?")) {
        await fetch(`${API_URL}/${id}`, { method: 'DELETE' });
        fetchTasks();
    }
}

// โหลดข้อมูลครั้งแรกเมื่อเปิดหน้าเว็บ
fetchTasks();