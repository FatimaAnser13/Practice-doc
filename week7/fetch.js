
import { useState, useEffect } from "react";

function TaskList() {

    const [tasks, setTasks] = useState([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);

    useEffect(() => {

        async function fetchTasks() {

            try {
                setLoading(true);
                setError(null);

                const response = await fetch(
                    "http://localhost:8000/tasks"
                );

                if (!response.ok) {
                    throw new Error("Failed to fetch tasks");
                }

                const data = await response.json();

                setTasks(data);

            } catch (err) {

                setError(err.message);

            } finally {

                setLoading(false);

            }
        }

        fetchTasks();

    }, []);

    if (loading) {
        return <p>Loading tasks...</p>;
    }

    if (error) {
        return <p>Error: {error}</p>;
    }

    return (
        <div>
            <h2>My Tasks</h2>

            {tasks.map((task) => (
                <p key={task.id}>
                    {task.title}
                </p>
            ))}
        </div>
    );
}

export default TaskList;
