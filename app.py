<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>No. 1 Hub</title>
<script src="https://cdn.tailwindcss.com"></script>
<style>
body {
  background: radial-gradient(circle at top, #0c0f1a, #000);
  font-family: 'Poppins', sans-serif;
  color: #e2e8f0;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: start;
  min-height: 100vh;
  padding: 60px 20px;
}
.card {
  background: rgba(255,255,255,0.05);
  backdrop-filter: blur(12px);
  border-radius: 20px;
  box-shadow: 0 0 20px rgba(0,0,0,0.35);
  max-width: 700px;
  width: 90%;
  padding: 40px 50px;
  transition: 0.3s;
}
.card:hover {
  box-shadow: 0 0 25px rgba(0,255,255,0.15);
}
.avatar {
  width: 140px;
  height: 140px;
  border-radius: 50%;
  margin-bottom: 15px;
  box-shadow: 0 0 20px #00f7ff55;
}
.tabs {
  display: flex;
  justify-content: center;
  margin-bottom: 25px;
  gap: 40px;
}
.tab-btn {
  cursor: pointer;
  font-weight: 500;
  color: #94a3b8;
  transition: 0.2s;
  border-bottom: 2px solid transparent;
}
.tab-btn:hover, .tab-btn.active {
  color: #00f7ff;
  border-color: #00f7ff;
}
.section {
  display: none;
  animation: fadeIn 0.3s ease;
}
.section.active { display: block; }
@keyframes fadeIn { from {opacity: 0;} to {opacity: 1;} }
.copy-btn {
  background: #00f7ff;
  color: #000;
  font-weight: 600;
  padding: 12px 28px;
  border-radius: 10px;
  transition: 0.2s;
}
.copy-btn:hover {
  background: #04c9cc;
}
a { color: #00f7ff; text-decoration: underline; }
</style>
</head>
<body>

<div class="card text-center">
  <img src="https://cdn.discordapp.com/attachments/1400784018609537104/1428978199076933702/bindsandplugins.png?ex=68f47727&is=68f325a7&hm=4d0e22c7a4ef88ce0e87be55fcde33ce47dd0c9a52f9c6e5abc4ad9ab6ad34aa&" class="avatar mx-auto">
  <h1 class="text-4xl font-bold mb-1 text-cyan-300">No. 1 Hub</h1>
  <p class="text-base opacity-70 mb-8">About Blox Fruits No 1 Hub</p>

  <div class="tabs">
    <span class="tab-btn active" data-tab="home">Home</span>
    <span class="tab-btn" data-tab="script">Script</span>
    <span class="tab-btn" data-tab="dev">Developer</span>
  </div>

  <!-- Home -->
  <div id="home" class="section active">
    <p class="text-base opacity-80 mb-6 leading-relaxed">
      Welcome to <span class="text-cyan-400 font-semibold">No. 1 Hub</span> —  
      the next-generation automation script for <b>Blox Fruits</b> Kaitun No 1.Hub,  
      fast farming, and full mobile/PC Supported.
    </p>
    <button id="copyBtn" class="copy-btn">Copy Script</button>
    <p id="copiedText" class="text-green-400 mt-3 hidden">Script Copied!</p>
  </div>

  <!-- Script -->
  <div id="script" class="section text-left">
    <h2 class="text-2xl font-semibold text-cyan-300 mb-3">Loadstring:</h2>
    <pre class="bg-black/40 p-4 rounded text-sm text-cyan-400 overflow-x-auto mb-5">
loadstring(game:HttpGet("https://api-loader-no1hub3-lua.onrender.com"))()
    </pre>

    <h3 class="text-xl font-semibold text-cyan-300 mb-3">Good For Auto Farming</h3>
    <p class="opacity-80 text-base leading-relaxed">
      No. 1 Hub is the hub good for you and make easily life.  
      If you think it expensive no no it very cheap and very good join us discord to get!.  
      dont worry about script not good you can try free script before buy it.
    </p>
  </div>

  <!-- Developer -->
  <div id="dev" class="section text-center">
    <h2 class="text-2xl font-semibold text-cyan-300 mb-3">Developer</h2>
    <p class="text-base opacity-80 mb-2">Created by <b>Baor</b> (Founder of No.1 Hub)</p>
    <p class="text-base mb-1">Discord: <a href="https://discord.gg/" target="_blank">https://discord.gg/yamwJhGzKN</a></p>
    <p class="text-base mb-1">Website: <span class="text-cyan-400">api-loader-no1hub3-lua.onrender.com</span></p>
    <p class="text-sm opacity-60 mt-4">No.1 Hub.</p>
  </div>
</div>

<script>
const tabs = document.querySelectorAll(".tab-btn");
const sections = document.querySelectorAll(".section");
tabs.forEach(btn=>{
  btn.addEventListener("click",()=>{
    tabs.forEach(b=>b.classList.remove("active"));
    btn.classList.add("active");
    sections.forEach(s=>s.classList.remove("active"));
    document.getElementById(btn.dataset.tab).classList.add("active");
  });
});

const scriptCode = `getgenv().Config = {
    ["Enable"] = true,
    ["Upgrade Race V2-V3"] = false,
    ["HopServerIfChest"] = 17,
    ["TweenSpeed"] = 230,
    ["Team"] = "Marines",
    ["Webhook"] = {
        ["Url"] = "",
        ["Enable"] = true,
        ["PingEveryoneWhenDone"] = true
    }
}

loadstring(game:HttpGet("https://api-loader-no1hub3-lua.onrender.com"))()`;

document.getElementById("copyBtn").addEventListener("click", async () => {
  await navigator.clipboard.writeText(scriptCode);
  const txt = document.getElementById("copiedText");
  txt.classList.remove("hidden");
  setTimeout(() => txt.classList.add("hidden"), 2000);
});
</script>

</body>
</html>
