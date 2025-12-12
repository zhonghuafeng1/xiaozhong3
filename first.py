import streamlit as st

st.set_page_config(page_title="可播放的音乐播放器", page_icon="🎵")
st.markdown("""
    <style>
    .stApp { background-color: #121212; color: #ffffff; }
    .stButton > button { background-color: #333; color: #fff; border: 1px solid #555; border-radius: 4px; }
    .stSlider > div > div { background-color: #444; }
    .stExpander { background-color: #222; }
    </style>
""", unsafe_allow_html=True)


st.title("🎵 简易音乐播放器")

if 'song_ind' not in st.session_state:
    st.session_state['song_ind'] = 0

# 歌曲列表（包含封面、标题、歌手、时长、音频链接）
songs = [
    {
        "cover": "https://p5.itc.cn/images01/20210506/8ba5af5eb61d448babfab77122b1dc05.jpeg",
        "title": "Bohemian Rhapsody",
        "singer": "Queen",
        "duration": "5:19",
        "audio_url": "https://music.163.com/song/media/outer/url?id=5257138.mp3"  # 你提供的音频链接
    },
    {
        "cover": "https://pic1.zhimg.com/v2-fb52522bb45b20f52b5c07cc3f2d60c9_r.jpg",
        "title": "爱情的索嗨",
        "singer": "广东说唱王",
        "duration": "2:22",
        "audio_url": "https://music.163.com/song/media/outer/url?id=3323077522.mp3"  # 可替换为其他音频ID
    },
    {
        "cover": "https://www.maoyouhe.com/wp-content/uploads/2023/07/4dd02e664ef7aab3554cdd312b0821f.png",
        "title": "大东北是我的家乡",
        "singer": "袁娅维TIA RAY",
        "duration": "3:46",
        "audio_url": "https://music.163.com/song/media/outer/url?id=3327141886.mp3"
    }
]

# 获取当前歌曲信息
current_song = songs[st.session_state['song_ind']]

# 布局：封面+歌曲信息
col_cover, col_info = st.columns([1, 2])
with col_cover:
    st.image(current_song["cover"], caption="专辑封面", width=150)
with col_info:
    st.subheader(current_song["title"])
    st.write(f"歌手: {current_song['singer']}")
    st.write(f"时长: {current_song['duration']}")

# 核心：播放当前歌曲的音频
st.subheader("🎧 播放音频")
st.audio(current_song["audio_url"], format="audio/mp3", start_time=0)

# 切换歌曲函数
def next_song():
    st.session_state['song_ind'] = (st.session_state['song_ind'] + 1) % len(songs)

def prev_song():
    st.session_state['song_ind'] = (st.session_state['song_ind'] - 1) % len(songs)

c1, c2 = st.columns([2, 2])
with c1:
    st.button("◀️上一首", on_click=prev_song, use_container_width=True)
with c2:
    st.button("▶️下一首", on_click=next_song, use_container_width=True)

st.write(f"⏸️ 0:00 / {current_song['duration']}")
st.progress(0)
