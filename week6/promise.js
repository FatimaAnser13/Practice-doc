///Promise
const promise = new promise((resolve, reject) => {
    let accepted = true;
    if (accepted) {
        resolve("order accepted!");    
    } else {
        reject("order rejected!");
    }
});


///Async/Await
function getData() {
    return new Promise((resolve) => {
        setTimeout(() => {
            resolve("Data received!");
        }, 2000);
    });
}

async function displayData() {

    console.log("Loading...");

    const result = await getData();

    console.log(result);
}

displayData();