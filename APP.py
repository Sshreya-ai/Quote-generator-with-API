<!DOCTYPE html>
<html>
<head>
    <title>Quote Generator 🌟</title>

    <style>
        body {
            font-family: Arial;
            text-align: center;
            margin-top: 100px;
            background: #f0f4f8;
        }

        h1 {
            color: #333;
        }

        #quote {
            font-size: 20px;
            margin: 20px;
            padding: 10px;
        }

        #author {
            margin-bottom: 20px;
            color: #555;
        }

        button {
            padding: 10px 20px;
            cursor: pointer;
        }
    </style>
</head>

<body>

    <h1>Quote Generator 🌟</h1>

    <div id="quote">Click below to get a quote</div>
    <div id="author"></div>

    <button onclick="getQuote()">New Quote</button>

    <script>
        async function getQuote() {
            try {
                let response = await fetch("https://api.quotable.io/random");
                let data = await response.json();

                document.getElementById("quote").innerText = data.content;
                document.getElementById("author").innerText = "- " + data.author;
            } catch (error) {
                document.getElementById("quote").innerText = "Failed to fetch quote 😢";
                document.getElementById("author").innerText = "";
            }
        }
    </script>

</body>
</html>
