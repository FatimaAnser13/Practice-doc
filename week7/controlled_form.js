import { useState } from "react";

function StudentForm() {

    const [name, setName] = useState("");

    function handleChange(event) {
        setName(event.target.value);
    }

    function handleSubmit(event) {
        event.preventDefault();
        alert("Student Name: " + name);
    }

    return (
        <form onSubmit={handleSubmit}>

            <label>Student Name:</label>

            <input
                type="text"
                value={name}
                onChange={handleChange}
                placeholder="Enter your name"
            />

            <button type="submit">Submit</button>

        </form>
    );
}

export default StudentForm;