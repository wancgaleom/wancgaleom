# Elongen Reels

**เล่าเรื่องยากให้เห็นภาพในคลิปเดียว** · Thai-first short video production

[YouTube](https://www.youtube.com/@ElongenReels) · [Instagram](https://www.instagram.com/elongenreels/) · [คู่มือสกิล](elongen-reels/SKILL.md)

## Elongen Reels 1.0 for Codex

เริ่มจากคำถามที่คนดูอยากรู้ แล้วใช้เสียงพากย์กำหนดจังหวะภาพและซับไทย รองรับคลิปความรู้ เรื่องสมมติ แอนิเมชัน 3D การตัดคลิปยาว การพากย์ข้ามภาษา และวิดีโอสาธิตเว็บไซต์

**ลองใช้**

> ใช้ $elongen-reels ทำคลิป 35 วินาทีเรื่องทำไมเรามองเห็นดวงจันทร์ตอนกลางวัน เปิดด้วยภาพที่ชวนสงสัย อธิบายด้วยโมเดล 3D ตรวจแหล่งข้อมูล และส่งพรีวิวก่อนเรนเดอร์จริง

> ใช้ $elongen-reels ตัดบทสัมภาษณ์เป็น 3 คลิป ระบุเวลาในต้นฉบับ แยกเสียงพูดกับเอฟเฟกต์ และทำซับไทย

## Install

Ask Codex to install the skill from [this folder](https://github.com/wancgaleom/wancgaleom/tree/main/elongen-reels) using skill-installer, or copy the folder into your Codex skills directory. No other skill pack is required. Rendering, transcription and speech synthesis depend on the tools available in your environment.

## Thai subtitle helper

Run from the repository root with Python 3.10 or later.

```sh
python elongen-reels/scripts/cues.py elongen-reels/examples/demo.csv demo.srt --duration 5
```

The helper checks timing, preserves Thai Unicode, and refuses to overwrite an existing file. It expects measured timestamps and does not transcribe audio.

## Acknowledgements

Original workflow and helper by wancgaleom. Workflow inspiration includes [Ricks Clips](https://github.com/JosuaZxz/ricks-clip-skill), Faceless Short Style, [NoCodeHack Animation Engine](https://github.com/nocodehack/animation-engine), [Cinematic Video Prompt](https://github.com/Rylaispirit/cinematic-video-prompt-skill) and [Subclip community workflows](https://github.com/subclip-app/community-video-editing-skills). Upstream code, media and skill packs are not bundled.
