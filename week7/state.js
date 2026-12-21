import { useState } from "react";

function App() {

    const [name, setName] = useState("Guest");

    return (
        <div>
            <h2>Hello, {name}</h2>

            <button onClick={() => setName("Sara")}>
                Change Name
            </button>
        </div>
    );
}

export default App;