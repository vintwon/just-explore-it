function myFunction() {
    fetch("/urls")
    .then(res => res.text())
    .then(data => {
        document.getElementById("video").src = `https://www.youtube.com/embed/${data}`;
    })
    .catch(err => {
        cons
