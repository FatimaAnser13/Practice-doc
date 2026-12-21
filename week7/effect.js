import {useEffect, useState} from "react";

function Tasks() {
    const [Tasks, setTasks] = useState([]);

    useEffect(() => {

        async function fetchTasks() {
            const response = await fetch(
                 "http://localhost:8000/tasks"
            );

            const data = await response.json();

            setTasks(data);
        }

        fetchTasks();
    }, []);

    return (
        <div>
            <h2> Tasks </h2>

            {tasks.map((tasks) =>(
                <p key={tasks.id}>{task.title}</p>
            ))}
        </div>
    );
}
export default tasks;


//With dependency array []
import { useEffect } from "react";

function App() {

    useEffect(() => {
        console.log("Component appeared");
    }, []);

    return <h1>Hello React</h1>;
}

export default App;