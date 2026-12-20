
from flask import Flask, render_template_string, jsonify
import requests
app = Flask(__name__)
PARAS = ["1. Alif Laam Meem","2. Sayaqool","3. Tilkar Rusul","4. Lan Tanalu","5. Walmohsanat","6. La Yuhibbullah","7. Wa Iza Samioo","8. Wa Lau Annana","9. Qalal Mala","10. Waalamoo","11. Yataziroon","12. Wa Mamin Daabbah","13. Wa Ma Ubarrio","14. Rubama","15. Subhanallazi","16. Qalal Malao","17. Iqtaraba","18. Qad Aflaha","19. Wa Qalallazina","20. Amman Khalaqa","21. Utlu Ma Oohiya","22. Wa Manyaqnut","23. Wa Mali","24. Faman Azlam","25. Ilaihi Yuraddu","26. Haa Meem","27. Qala Fama Khatbukum","28. Qad Sami Allah","29. Tabarakallazi","30. Amma Yatasa'aloon"]
SURA = [1,2,2,3,4,4,5,6,7,8,9,11,12,13,15,16,17,18,21,23,25,27,29,31,33,36,39,41,46,58]
QARIS = [{"n":"Mishary Rashid","c":"ar.alafasy"},{"n":"Abdul Basit","c":"ar.abdulbasitmurattal"},{"n":"Saad Al Ghamdi","c":"ar.aymanswoaid"}]
DUAS = [("Sone ki Dua","Allahumma Bismika Amootu Wa Ahya"),("Jaagne ki Dua","Alhamdulillahillazi Ahyana"),("Khane se pehle","Bismillahi Wa Ala Barakatillah"),("Khane ke baad","Alhamdulillahillazi Atamana"),("Safar ki Dua","Subhanallazi Sakhkhara Lana Haza"),("Touba ki Dua","Astaghfirullaha Rabbi Min Kulli Zanbin")]
USOOL = [("1. Kalma","La Ilaha Illallah Muhammadur Rasoolullah"),("2. Namaz","Din me 5 waqt Namaz farz hai"),("3. Roza","Ramzan ke 30 Roze farz hain"),("4. Zakat","Maal ka 2.5 percent gareebon ko dena"),("5. Hajj","Zindagi me ek baar Hajj farz hai")]
HTML = """
<!DOCTYPE html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><style>*{box-sizing:border-box}body{margin:0;background:#f2f7f2;padding:0 0 90px 0;font-family:system-ui}.top{background:#0b6b3a;padding:12px;text-align:center;color:#fff}.card{background:#fff;border-radius:14px;padding:14px;margin:12px}button{width:100%;padding:12px;margin:5px 0;border:0;border-radius:10px;background:#0b6b3a;color:#fff;font-size:16px}select{width:100%;padding:11px;border-radius:10px}audio{width:100%}.para{background:#eaf5ee;padding:10px;border-radius:10px;margin:6px 0}.box{background:#fffbe6;padding:10px;border-radius:10px;display:none}.nav{position:fixed;bottom:0;left:0;right:0;background:#fff;display:flex;border-top:1px solid #ddd;padding:6px}.nav button{flex:1;margin:3px;background:#eaf5ee;color:#0b6b3a}.nav button.active{background:#0b6b3a;color:#fff}.page{display:none}.page.active{display:block}</style></head>
<body><div class="top"><h1>Islamic App</h1></div>
<div id="page-quran" class="page active"><div class="card"><h2>Quran - 30 Pare</h2><select id="qari">{% for q in qaris %}<option value="{{q.c}}">{{q.n}}</option>{% endfor %}</select>{% for i in range(30) %}<div class="para"><b>{{paras[i]}}</b><br><button onclick="playPara({{i}})">Play Suno</button><audio id="audio-{{i}}" controls preload="none"></audio></div>{% endfor %}</div></div>
<div id="page-dua" class="page"><div class="card"><h2>Masnoon Duaen</h2>{% for d in duas %}<button onclick="tog({{loop.index0}})">{{d[0]}}</button><div id="dua-{{loop.index0}}" class="box"><b>{{d[1]}}</b></div>{% endfor %}</div></div>
<div id="page-namaz" class="page"><div class="card"><h2>Namaz Times - Karachi</h2><p id="times">Loading...</p></div><div class="card"><h2>Namaz Ka Tarika</h2><p>1. Niyat, 2. Allahu Akbar, 3. Sana, 4. Surah Fatiha, 5. Ruku, 6. Qauma, 7. Sajda, 8. Attahiyat + Salam</p></div></div>
<div id="page-usool" class="page"><div class="card"><h2>Islam Ke 5 Usool</h2>{% for u in usool %}<button onclick="tog('u{{loop.index0}}')">{{u[0]}}</button><div id="dua-u{{loop.index0}}" class="box"><b>{{u[1]}}</b></div>{% endfor %}</div></div>
<div class="nav"><button id="btn-quran" class="active" onclick="show('quran')">Quran</button><button id="btn-dua" onclick="show('dua')">Duaen</button><button id="btn-namaz" onclick="show('namaz')">Namaz</button><button id="btn-usool" onclick="show('usool')">5 Usool</button></div>
<script>let S={{sura}};function show(n){document.querySelectorAll('.page').forEach(p=>p.classList.remove('active'));document.querySelectorAll('.nav button').forEach(b=>b.classList.remove('active'));document.getElementById('page-'+n).classList.add('active');document.getElementById('btn-'+n).classList.add('active')}function tog(i){let e=document.getElementById('dua-'+i);e.style.display=e.style.display==='block'?'none':'block'}function playPara(i){let q=document.getElementById('qari').value;let s=S[i];let a=document.getElementById('audio-'+i);document.querySelectorAll('audio').forEach(x=>{if(x!==a)x.pause()});a.src="https://cdn.islamic.network/quran/audio-surah/128/"+q+"/"+s+".mp3";a.play()}fetch('/api/times').then(r=>r.json()).then(d=>{document.getElementById('times').innerHTML="Fajar: "+d.Fajr+"<br>Zuhar: "+d.Dhuhr+"<br>Asar: "+d.Asr+"<br>Maghrib: "+d.Maghrib+"<br>Isha: "+d.Isha})</script></body></html>
"""
@app.route("/")
def home():
    return render_template_string(HTML, paras=PARAS, qaris=QARIS, duas=DUAS, usool=USOOL, sura=SURA)
@app.route("/api/times")
def times():
    try:
        r = requests.get("https://api.aladhan.com/v1/timingsByCity?city=Karachi&country=Pakistan&method=1", timeout=10)
        d = r.json()["data"]["timings"]
        return jsonify({k: d[k][:5] for k in ["Fajr","Dhuhr","Asr","Maghrib","Isha"]})
    except:
        return jsonify({"Fajr":"--","Dhuhr":"--","Asr":"--","Maghrib":"--","Isha":"--"})
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
