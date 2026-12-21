import { useState } from "react";

function App() {
    const [name, setName] = useState("");

    return (
        <div>
            <InputComponent
                name={name}
                setName={setName}
            />

            <DisplayComponent name={name} />
        </div>
    );
}