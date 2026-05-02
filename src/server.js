const express = require("express");
const fs = require("fs");
const path = require("path");

const app = express();

app.use(express.static("public"));

app.get("/urls", (req, res) => {
    const filePath = path.join(__dirname, "urls.txt");

    fs.readFile(filePath, "utf8", (err, data) => {
        if (err) {
            console.error(err);
            return res.status(500).send("Error reading file");
        }


        const lines = data.split(/\r?\n/).filter(line => line.trim());

        if (lines.length === 0) {
            return res.send("File is empty");
        }

        const randomLine = lines[Math.floor(Math.random() * lines.length)];

        res.send(randomLine);
    });
});

// Start server
app.listen(3000, "0.0.0.0", () => {
    console.log("running on http://localhost:3000");
});




