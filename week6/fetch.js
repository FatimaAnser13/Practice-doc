async function loadTasks() {
    try {
        const response =await fetch("http://localhost:8000/tasks");
        if(!response.ok) {
            throw new Error('Request failed with status ${response.status}');
        }
        const tasks = await response.json();
        console.log(tasks);
    } catch (error) {
        console.log("Could not load tasks:", error.msg);
    }
}