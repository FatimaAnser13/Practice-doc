//AND (& &)
let age = 22;
let hasID = true;

if (age >= 18 && hasID == true) {
    console.log("You can enter");
}

//OR (||)
let hasEmail = false;
let hasPhone = true;

if (hasEmail || hasPhone) {
    console.log("You can register");
}

//NOT (!)
let isLoggedIn = false;

if (!isLoggedIn) {
    console.log("Please login");
}


//MAP function
const prices = [12,22,345,67,111]
const updatedprices = prices.map(price => price + 50);
console.log(updatedprices)


//Filter 
const numbers = [10, 15, 20, 25, 30];
const result = numbers.filter(num => num > 20);
console.log(result);

const students_marks = [
    { name: "Ali", marks: 85 },
    { name: "Sara", marks: 45 },
    { name: "Sofia", marks: 35 }
];
const passedStudents = students.filter(student => student.marks >= 50);
console.log(passedStudents);

//Find 
const students = [
    { id: 1, name: "Ali" },
    { id: 2, name: "Sara" },
];
const student = students.find(s => s.id === 2);
console.log(student);


//Reduce
const cart = [
    { product: "Laptop", price: 50000 },
    { product: "Mouse", price: 1500 },
    { product: "Keyboard", price: 2500 }
];
const totalPrice = cart.reduce((total, item) => {
    return total + item.price;
}, 0);
console.log(totalPrice);





// Object
const std = {
    id: 11,
    name: "Sana",
    course: "Python",
    mark: 90
};

// Destructuring
const { name, course, mark } = std;

// Spread
const updatedStd = {
    ...std,
    mark: 95,
    city: "Lahore"
};

console.log("Student:", name);
console.log("Course:", course);
console.log("Original Marks:", mark);
console.log("Updated Student:", updatedStd);


///truthy, Falsy & Handy operators
const product = {
    name: "",
    id: null,
    Total_items: 0
};

const productname = product.name || "Bag";
const productid = product.id ?? 10;
const Total_items = product.Total_items ?? "Not Selected";

console.log(productname);
console.log(productid);
console.log(Total_items);

