import time
import streamlit as st
from PIL import Image, ImageOps, ImageDraw

st.set_page_config(page_title="LittleCircle V0.7", page_icon="🌱", layout="wide")

st.markdown("""
<style>
.stApp{background:linear-gradient(180deg,#fbfaf7,#f1f6f2)}
.block-container{max-width:1200px;padding:1rem 1.3rem 4rem}
.hero{padding:28px 30px;border-radius:28px;background:linear-gradient(135deg,#e7f3eb,#f8eee1);border:1px solid #dbe8df;margin-bottom:18px}
.hero h1{margin:0;color:#23372c;font-size:2.35rem}
.card{background:white;border:1px solid #e1e7e2;border-radius:20px;padding:20px;box-shadow:0 8px 28px #273d3010}
.metric{background:white;border:1px solid #e1e7e2;border-radius:18px;padding:15px;text-align:center}
.soft{background:#f5f8f5;border:1px solid #e1e9e2;border-radius:16px;padding:14px}
.privacy{background:#edf7f0;border:1px solid #d4e8d9;border-radius:18px;padding:15px;color:#31543d}
.dialogue{font-size:1.22rem;line-height:1.5;background:white;border:1px solid #e2e7e1;border-radius:18px;padding:18px}
.bigword{text-align:center;font-size:3rem;font-weight:850;color:#315b45}
.step{font-size:.8rem;color:#718078;text-transform:uppercase;letter-spacing:.08em;font-weight:700}
.breakbox{background:linear-gradient(135deg,#eef7ef,#fff8ed);border:1px solid #dfe9df;border-radius:22px;padding:24px;text-align:center}
</style>
""", unsafe_allow_html=True)

if "page" not in st.session_state:
    st.session_state.update(
        page="welcome", baby="", age="9-12 months", mode="Baby only",
        env="Warm home", duration=10, family={}, voices={},
        story="Teddy's Missing Adventure", scene=0, done=[],
        response=None, started_at=None, branch_count=0, energy="Playful",
        break_after=3, break_stage=False
    )

STORIES = {
"Teddy's Missing Adventure": {
"title":"🧸 Teddy's Missing Adventure",
"goal":"attention • object recognition • turn-taking • early vocabulary",
"scenes":[
("The Mystery","Mom","TEDDY","Oh! Teddy is missing. Can you help me find Teddy?",
["👀 Baby looks around","↔️ Baby looks away"],
{"👀 Baby looks around":"I see you looking! Let's search together. 🔎","↔️ Baby looks away":"That's okay. I'll make the search smaller and more exciting."}),
("Dad Has a Clue","Dad","BALL","I found a BALL! Is Teddy hiding near it?",
["👋 Baby reaches/moves","🙂 Baby watches"],
{"👋 Baby reaches/moves":"You noticed the ball! Great exploring! 🎉","🙂 Baby watches":"Let's bring the ball closer and make it easy to see."}),
("Grandma's Question","Grandma","WHERE?","Where could Teddy be? Let's look under the table!",
["👀 Baby looks","↔️ Baby looks away"],
{"👀 Baby looks":"There! You helped Grandma search! 👏","↔️ Baby looks away":"No problem. Grandma will give you another clue."}),
("A Little Woof","Grandpa","DOG","I hear a little woof! Did Teddy meet a DOG?",
["🎙️ Baby makes a sound","🙂 Baby is quiet"],
{"🎙️ Baby makes a sound":"I heard you! Woof woof! 🐶","🙂 Baby is quiet":"I'll make the animal sound once more, then wait."}),
("Teddy Returns","Mom","HI!","There you are, Teddy! Can you wave hello?",
["👋 Baby waves","🙂 Baby watches"],
{"👋 Baby waves":"Teddy says HI! You did it! 👋🎉","🙂 Baby watches":"Teddy is waving for you. Hello, little friend!"})
]},
"Garden Discovery": {
"title":"🌼 Garden Discovery",
"goal":"colors • animals • movement • early vocabulary",
"scenes":[
("Hello Garden","Mom","FLOWER","Look at this FLOWER! Can you find one with your eyes?",
["👀 Baby looks","🙂 Baby watches"],
{"👀 Baby looks":"Beautiful looking! 🌼","🙂 Baby watches":"Let's make the flower wiggle!"}),
("Butterfly Friend","Dad","FLY","A butterfly can FLY. Can you move your hands like wings?",
["👋 Baby moves","🙂 Baby watches"],
{"👋 Baby moves":"You're flying! 🦋","🙂 Baby watches":"I'll show you slowly. Flap, flap!"}),
("Grandma Finds Red","Grandma","RED","Grandma found something RED. Can you look?",
["👀 Baby looks","↔️ Baby looks away"],
{"👀 Baby looks":"You found red! ❤️","↔️ Baby looks away":"Let's bring the red object closer."}),
("Bird Sound","Grandpa","BIRD","Tweet tweet! Can you listen for the BIRD?",
["🎙️ Baby makes a sound","🙂 Baby is quiet"],
{"🎙️ Baby makes a sound":"Tweet tweet back! 🐦","🙂 Baby is quiet":"We'll listen together."}),
("Garden Dance","Mom","DANCE","The garden is having a tiny DANCE. Clap and sway!",
["👋 Baby moves","🙂 Baby watches"],
{"👋 Baby moves":"Dance party! 🎉","🙂 Baby watches":"Let's do one tiny move together!"})
]},
"Bedtime Moon": {
"title":"🌙 Bedtime Moon",
"goal":"social connection • body awareness • gentle language • calm transition",
"scenes":[
("Moon Hello","Mom","MOON","The MOON is saying hello. Can you look up?",
["👀 Baby looks","🙂 Baby watches"],
{"👀 Baby looks":"Hello, moon! 🌙","🙂 Baby watches":"We'll look together."}),
("Dad's Quiet Clap","Dad","CLAP","One quiet CLAP. Can you copy me?",
["👋 Baby moves","🙂 Baby watches"],
{"👋 Baby moves":"A lovely quiet clap! 👏","🙂 Baby watches":"I'll do it once more, slowly."}),
("Grandma's Nose","Grandma","NOSE","Where is your NOSE? Can you touch it?",
["👋 Baby touches/moves","🙂 Baby watches"],
{"👋 Baby touches/moves":"There it is! Your nose! 👃","🙂 Baby watches":"Grandma will point to hers."}),
("Grandpa's Lullaby","Grandpa","NIGHT","It's getting quiet. Good NIGHT, little explorer.",
["🎙️ Baby makes a sound","🙂 Baby is quiet"],
{"🎙️ Baby makes a sound":"I hear you. Good night. ❤️","🙂 Baby is quiet":"A peaceful little moment."}),
("Goodnight Family","Mom","BYE","Everyone says BYE. We'll play again another day.",
["👋 Baby waves","🙂 Baby watches"],
{"👋 Baby waves":"Bye-bye! 🌙","🙂 Baby watches":"The family waves goodbye."})
]}
}

OFFLINE = {
"Teddy's Missing Adventure": [
"🧸 Any stuffed toy: hug it, wave to it, or hide it safely.",
"🛋️ No stuffed toy: use a pillow or blanket and call it Teddy.",
"👋 No object needed: wave goodbye to Teddy together.",
"🤲 Baby-only option: clap, wave, cuddle, or make a gentle animal sound."
],
"Garden Discovery": [
"🌿 Look for any safe leaf, plant, or natural object.",
"🔴 If there is no red object, choose any visible color.",
"🦋 No object needed: move arms like butterfly wings.",
"👏 Baby-only option: clap and sway to the garden rhythm."
],
"Bedtime Moon": [
"🌙 Look toward a window if the moon is visible.",
"🪟 If the moon is not visible, point to any gentle light or simply pretend.",
"❤️ Hug a parent/caregiver and say goodnight.",
"👋 No object needed: wave goodnight together."
]
}

def go(page):
    st.session_state.page = page
    st.rerun()

def people():
    return [r for r in ["Mom","Dad","Grandma","Grandpa"]
            if st.session_state.family.get(r,{}).get("name") or st.session_state.family.get(r,{}).get("img")]

def make_avatar(img, role, name):
    out = Image.new("RGB",(360,520),(246,241,232))
    d = ImageDraw.Draw(out)
    body = {"Mom":(205,145,160),"Dad":(93,128,160),"Grandma":(145,123,166),"Grandpa":(120,150,112)}.get(role,(130,145,150))
    d.rounded_rectangle((95,205,265,430),40,fill=body)
    d.rounded_rectangle((120,400,165,500),18,fill=(70,75,82))
    d.rounded_rectangle((195,400,240,500),18,fill=(70,75,82))
    if img:
        side=min(img.size)
        x=(img.width-side)//2
        y=max(0,(img.height-side)//10)
        face=ImageOps.fit(img.crop((x,y,x+side,y+side)),(130,130))
        mask=Image.new("L",(130,130),0)
        ImageDraw.Draw(mask).ellipse((0,0,129,129),fill=255)
        out.paste(face,(115,65),mask)
    else:
        d.ellipse((115,65,245,195),fill=(215,180,150))
    d.text((20,485),name or role,fill=(45,55,48))
    return out

def world_image(env):
    img=Image.new("RGB",(1000,420),(240,235,225))
    d=ImageDraw.Draw(img)
    if env=="Warm home":
        d.rectangle((0,0,1000,300),fill=(245,232,213))
        d.rectangle((0,300,1000,420),fill=(211,179,131))
        d.rectangle((680,115,860,300),fill=(230,199,163))
        d.rectangle((720,155,820,220),fill=(180,210,220))
        d.ellipse((95,60,175,140),fill=(241,198,112))
    elif env=="Sunny park":
        d.rectangle((0,0,1000,300),fill=(218,239,251))
        d.rectangle((0,300,1000,420),fill=(135,185,105))
        d.ellipse((75,45,160,130),fill=(249,211,108))
        d.rectangle((520,225,550,330),fill=(120,86,58))
        d.ellipse((475,170,595,270),fill=(100,160,91))
    else:
        d.rectangle((0,0,1000,300),fill=(231,225,244))
        d.rectangle((0,300,1000,420),fill=(157,184,197))
        d.rectangle((510,170,760,290),fill=(190,155,116))
        d.rectangle((575,120,690,190),fill=(205,220,225))
    d.text((28,25),env,fill=(60,75,65))
    return img

st.markdown('<div class="hero"><h1>🌱 LittleCircle</h1><p>V0.7 — Family Adventure Engine</p></div>', unsafe_allow_html=True)

if st.session_state.page=="welcome":
    a,b=st.columns([1.25,1])
    with a:
        st.markdown('<div class="step">V0.7 prototype</div>',unsafe_allow_html=True)
        st.markdown("## Learning hidden inside a family adventure")
        st.write("The goal is not to make a baby sit through lessons. It is to make a short, warm interaction that feels like family members are playing with the child.")
        x,y,z=st.columns(3)
        x.markdown('<div class="metric"><b>🎭 Characters</b><br>family roles</div>',unsafe_allow_html=True)
        y.markdown('<div class="metric"><b>🌳 Worlds</b><br>home • park • office</div>',unsafe_allow_html=True)
        z.markdown('<div class="metric"><b>🌱 Offline</b><br>zero-equipment options</div>',unsafe_allow_html=True)
        if st.button("🌱 Build our family world",type="primary",use_container_width=True): go("profile")
    with b:
        st.markdown('<div class="card"><h3>V0.7 safety philosophy</h3><p><b>Short, intentional sessions.</b></p><p>No infinite feed. No infant recording. No assumption that the family owns a particular toy.</p><hr><b>Future direction:</b> local sensing with immediate deletion of raw infant audio/video.</div>',unsafe_allow_html=True)

elif st.session_state.page=="profile":
    st.markdown('<div class="step">Step 1 of 7</div>',unsafe_allow_html=True)
    st.markdown("## 👶 Baby profile")
    st.session_state.baby=st.text_input("Baby's first name",value=st.session_state.baby)
    ages=["6-9 months","9-12 months","12-18 months","18-24 months","24-36 months"]
    st.session_state.age=st.selectbox("Age range",ages,index=ages.index(st.session_state.age))
    st.session_state.duration=st.slider("Maximum session length (minutes)",5,20,st.session_state.duration,5)
    st.markdown('<div class="privacy"><b>Important:</b> age ranges guide content design. LittleCircle is an entertainment/learning prototype, not a developmental assessment or medical tool.</div>',unsafe_allow_html=True)
    if st.button("Family setup →",type="primary"): go("family")

elif st.session_state.page=="family":
    st.markdown('<div class="step">Step 2 of 7</div>',unsafe_allow_html=True)
    st.markdown("## 👨‍👩‍👧 Family characters")
    cols=st.columns(4)
    for role,col in zip(["Mom","Dad","Grandma","Grandpa"],cols):
        with col:
            old=st.session_state.family.get(role,{})
            name=st.text_input(f"{role}'s name",value=old.get("name",""),key="name_"+role)
            file=st.file_uploader("Photo",type=["jpg","jpeg","png"],key="photo_"+role)
            img=Image.open(file).convert("RGB") if file else old.get("img")
            st.session_state.family[role]={"name":name,"img":img}
            if img: st.image(make_avatar(img,role,name),width=165)
            st.caption("Body-avatar prototype")
    st.markdown('<div class="soft"><b>Future avatar pipeline:</b> multiple consented adult reference photos → full-body likeness → clothing/gesture controls → animation.</div>',unsafe_allow_html=True)
    if st.button("Voice Studio →",type="primary"): go("voice")

elif st.session_state.page=="voice":
    st.markdown('<div class="step">Step 3 of 7</div>',unsafe_allow_html=True)
    st.markdown("## 🎙️ Voice Studio")
    st.write("Adult voice samples are optional. V0.7 keeps them only in the active Streamlit session.")
    for role in people():
        st.markdown(f"### {st.session_state.family[role].get('name') or role}")
        audio=st.audio_input("Record a short sample",key="voice_"+role)
        if audio:
            st.session_state.voices[role]=audio
            st.audio(audio)
    st.markdown('<div class="privacy"><b>Production rule:</b> explicit adult consent → secure storage → revocation → deletion. Voice data must never be silently reused for unrelated training.</div>',unsafe_allow_html=True)
    if st.button("Adventure planning →",type="primary"): go("settings")

elif st.session_state.page=="settings":
    st.markdown('<div class="step">Step 4 of 7</div>',unsafe_allow_html=True)
    st.markdown("## 🎬 Adventure planning")
    names=list(STORIES)
    labels=[STORIES[k]["title"] for k in names]
    selected=st.radio("Choose an adventure",labels)
    st.session_state.story=names[labels.index(selected)]
    st.markdown(f'<div class="card"><b>Learning goals:</b> {STORIES[st.session_state.story]["goal"]}</div>',unsafe_allow_html=True)
    st.session_state.env=st.radio("World",["Warm home","Sunny park","Family office"],horizontal=True)
    st.image(world_image(st.session_state.env),use_container_width=True)
    st.session_state.mode=st.radio("Social setup",["Baby only","Parent + Baby","Family together"],horizontal=True)
    st.session_state.energy=st.radio("Character energy",["Calm & gentle","Playful","High-energy"],horizontal=True)
    st.session_state.break_after=st.select_slider("Offer an offline break after scene",options=[1,2,3,4,5],value=3)
    st.markdown('<div class="soft"><b>Zero-equipment promise:</b> every offline activity has an option requiring no particular toy or object.</div>',unsafe_allow_html=True)
    if st.button("Start adventure →",type="primary"):
        st.session_state.scene=0
        st.session_state.done=[]
        st.session_state.response=None
        st.session_state.branch_count=0
        st.session_state.break_stage=False
        st.session_state.started_at=time.time()
        go("story")

elif st.session_state.page=="story":
    story=STORIES[st.session_state.story]
    idx=st.session_state.scene
    scene_name,role,word,line,choices,reactions=story["scenes"][idx]
    roster=people()
    actual=role if role in roster else (roster[idx%len(roster)] if roster else role)
    data=st.session_state.family.get(actual,{})
    elapsed=int(time.time()-st.session_state.started_at) if st.session_state.started_at else 0
    remaining=max(0,st.session_state.duration*60-elapsed)
    mins,secs=divmod(remaining,60)
    if remaining<=0:
        go("complete")
    st.progress((idx+1)/len(story["scenes"]),text=f"Scene {idx+1} of {len(story['scenes'])} • {mins}:{secs:02d} remaining")
    st.image(world_image(st.session_state.env),use_container_width=True)
    left,right=st.columns([.55,1.45])
    with left:
        if data.get("img"): st.image(make_avatar(data["img"],actual,data.get("name")),width=185)
        st.markdown(f"### {data.get('name') or actual}")
        st.caption(f"{st.session_state.energy} character")
    with right:
        st.markdown(f"### {story['title']} — {scene_name}")
        st.markdown(f'<div class="bigword">{word}</div>',unsafe_allow_html=True)
        st.markdown(f'<div class="dialogue">"{line}"</div>',unsafe_allow_html=True)
        cue={
            "Baby only":"<b>Baby-only:</b> the character carries the interaction.",
            "Parent + Baby":"<b>Parent cue:</b> participate briefly, then give baby a turn.",
            "Family together":"<b>Family cue:</b> take turns; one family character leads and another reacts."
        }
        st.markdown(f'<div class="soft">{cue[st.session_state.mode]}</div>',unsafe_allow_html=True)
        st.markdown('<div class="soft"><b>V0.7 sensing simulation:</b> choose the observable baby response. No infant camera/audio is processed or stored.</div>',unsafe_allow_html=True)
        response=st.radio("Baby response",choices,horizontal=True,key=f"response_{idx}")
        if st.button("Let the family respond →",type="primary",use_container_width=True):
            st.session_state.response=response
            st.session_state.branch_count+=1
            st.rerun()
        if st.session_state.response:
            st.success(reactions[st.session_state.response])
            if idx+1==st.session_state.break_after and not st.session_state.break_stage:
                st.session_state.break_stage=True
                st.markdown('<div class="breakbox"><h3>🌱 Tiny real-world pause</h3><p>Let’s do one small movement together before the next scene.</p><p><b>Try:</b> wave, clap, stretch, cuddle, or simply look around the room.</p></div>',unsafe_allow_html=True)
            if st.button("Continue story →",use_container_width=True):
                st.session_state.done.append((scene_name,word,reactions[st.session_state.response]))
                st.session_state.response=None
                if idx==len(story["scenes"])-1:
                    go("complete")
                else:
                    st.session_state.scene+=1
                    st.rerun()
        if st.button("End adventure now"):
            go("complete")

elif st.session_state.page=="complete":
    story=STORIES[st.session_state.story]
    st.markdown('<div class="step">Adventure complete</div>',unsafe_allow_html=True)
    st.markdown("## 🎉 The adventure is finished")
    a,b,c=st.columns(3)
    a.markdown(f'<div class="metric"><b>{len(st.session_state.done)}</b><br>story moments</div>',unsafe_allow_html=True)
    b.markdown(f'<div class="metric"><b>{st.session_state.branch_count}</b><br>adaptive moments</div>',unsafe_allow_html=True)
    c.markdown('<div class="metric"><b>Screen break</b><br>now</div>',unsafe_allow_html=True)
    st.markdown("### 🌱 Choose your real-world continuation")
    options=OFFLINE[st.session_state.story]
    chosen=st.radio("What fits your home today?",options)
    st.markdown(f'<div class="breakbox"><h3>Now, away from the screen</h3><p>{chosen}</p></div>',unsafe_allow_html=True)
    st.markdown("### What we practiced")
    st.write(story["goal"])
    for scene_name,word,reply in st.session_state.done:
        st.write(f"✓ **{scene_name}** — {word} — {reply}")
    st.markdown('<div class="privacy"><b>Privacy:</b> V0.7 does not analyze or store infant camera/video/audio. Baby responses were simulated manually for this prototype.</div>',unsafe_allow_html=True)
    if st.button("Choose another adventure",type="primary"): go("settings")
    if st.button("Restart setup"): go("welcome")

st.caption("LittleCircle V0.7 • Family Adventure Engine prototype • Not a medical/developmental assessment")
