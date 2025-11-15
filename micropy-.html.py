    html = f"""
    <!DOCTYPE html>
    <html><head>
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <title>SmartCook</title>
        <style>
            body {{ font-family: sans-serif; background: #111; color: #fff; text-align:center; }}
            button {{ padding: 10px 20px; margin:5px; border:none; border-radius:8px; font-weight:bold; cursor:pointer; }}
            .chop {{ background: lightgreen; }}
            .heat {{ background: lightblue; }}
            .blend {{ background: lightcoral; }}
            .box {{ margin:20px auto; max-width:400px; padding:15px; background:#222; border-radius:10px; text-align:left; }}
            input[type=text] {{ padding:8px; width:80%; border-radius:5px; border:1px solid #555; background:#333; color:#fff; }}
            .submit-btn {{ background:#ffb84d; color:#111; padding:8px 15px; border:none; border-radius:5px; font-weight:bold; cursor:pointer; }}
        </style>
    </head><body>
        <h2 style="color:#00e6b8;">SmartCook</h2>
        <div class="box">
            <button class="chop" onclick="fetch('/chop').then(()=>location.reload())">Chop {'ON' if chop_state else 'OFF'}</button>
            <button class="heat" onclick="fetch('/heat').then(()=>location.reload())">Heat {'ON' if heat_state else 'OFF'}</button>
            <button class="blend" onclick="fetch('/blend').then(()=>location.reload())">Blend {'ON' if blend_state else 'OFF'}</button>
            <button onclick="fetch('/weather').then(()=>location.reload())">Update Weather</button>
        </div>
        <div class="box">
            <form method="POST" action="/">
                <input type="text" name="recipe_query" placeholder="Enter recipe query (e.g., chicken rice)" required>
                <button type="submit" class="submit-btn">Get Recipe</button>
            </form>
            <p><strong>Last query:</strong> {last_query}</p>
            <p><strong>Recipe result:</strong><br><span id="recipe_text">{recipe_result}</span></p>
            <!-- 🔊 VOICE ADDITION -->
            <button class="submit-btn" style="background:orange;color:#111;" onclick="speakRecipe()">&#128266;
 Read Recipe</button>
        </div>
        <div class="box">
            <p><strong>Weather:</strong> {weather_info}</p>
        </div>
        <div class="box">
            <h3 style="color:lightyellow;">COOK Feedback</h3>
            <form action="https://formsubmit.co/astech4245@gmail.com" method="POST">
                <input type="hidden" name="_captcha" value="false">
                <input type="hidden" name="_subject" value="SmartCook User Feedback">
                <input type="hidden" name="_template" value="table">
                <input type="text" name="name" placeholder="Your name" required
                       style="padding:8px;width:90%;border-radius:5px;margin:5px 0;background:#333;color:#fff;"><br>
                <input type="email" name="email" placeholder="Your email (optional)"
                       style="padding:8px;width:90%;border-radius:5px;margin:5px 0;background:#333;color:#fff;"><br>
                <textarea name="message" placeholder="Your thoughts or challenges..."
                          required style="padding:8px;width:90%;height:80px;border-radius:5px;margin:5px 0;background:#333;color:#fff;"></textarea><br>
                <button type="submit" class="submit-btn" style="background:lightgreen;color:#111;">Send Feedback</button>
            </form>
        </div>

        <!-- 🔊 VOICE SCRIPT -->
        <script>
          function speakRecipe() {{
              let text = document.getElementById('recipe_text').innerText || 'No recipe available.';
              let speech = new SpeechSynthesisUtterance(text);
              speech.rate = 1.0;
              speech.pitch = 1.0;
              speech.lang = 'en-GB';
              window.speechSynthesis.speak(speech);
          }}
        </script>

    </body></html>
    """