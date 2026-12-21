function Student({ name, course }) {
    return (
        <h2>
            {name} is learning {course}
        </h2>
    );
}

function App() {
    return (
        <Student
            name="Ali"
            course="JavaScript"
        />
    );
}