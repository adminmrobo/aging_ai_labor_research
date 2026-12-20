"""
jobs.jsonl 을 만든다.

인물 고정값과 공통 수위 기준을 한자리에 모아 두고 조합하므로,
머리 모양이나 옷이 그림마다 달라지는 일을 막는다.
프롬프트를 고칠 때는 이 파일을 고치고 다시 돌린다.

    python docs/image_jobs/build_jobs.py
"""

import json
import pathlib

# ---------------------------------------------------------------- 인물 고정값
# 참고 그림(refs/*.png)을 보고 적은 값. 그림마다 같은 문장을 쓴다.
DOCTOR = ("the Professor, an adult man in his forties, dark brown spiky hair with a white streak "
          "over his left temple, round teal-rimmed glasses, white lab coat over a dark grey "
          "waistcoat and tie")
HARU = ("Haru, a woman in her twenties, long pink hair with a single navy-blue streak down the "
        "center of her bangs, two round buns on top of her head, blue eyes, white lab coat over a "
        "lavender hoodie")
FLY = ("the Fruit-fly Researcher, an anthropomorphic fruit fly with a dark insect body, a blue and "
       "gold helmet with large round red compound-eye goggles, two curling pink and blue cable "
       "antennae, transparent wings, white lab coat")
BOT = ("AbaBot, a small retro robot with a boxy beige computer-monitor head showing a green screen "
       "with two simple dot eyes and a smile, a thin antenna on top, a wooden abacus mounted on its "
       "chest, short tracked base")
SIA = ("Sia, a woman in her twenties, long straight black hair, grey eyes, small drop earrings, "
       "dark navy laboratory dress with a white collar, a grey bow at the collar and a white work "
       "apron")
MOA = ("Moa, a woman in her twenties, long wavy light-brown hair, a white frilled headband with a "
       "white ribbon above her left ear, brown eyes, cream blouse under a tan cardigan and a white "
       "work apron")

REF = {"doctor": "refs/doctor_base.png", "haru": "refs/haru_base.png",
       "fly": "refs/fruitfly_base.png", "bot": "refs/jupanbot_base.png",
       "sia": "refs/sia_base.png", "moa": "refs/moa_base.png"}

# ---------------------------------------------------------------- 공통 줄
STYLE = ("High-resolution 16-bit RPG pixel art, drawn directly at large size with small dense "
         "pixels so that faces, hands and props stay finely detailed; bright daytime laboratory "
         "palette, clean white background, soft daylight from a window on the left.")

# 공통 수위 기준 (2026-12-14판). 모든 프롬프트 끝에 그대로 붙인다.
BASELINE = (
    "All characters are adults (the Professor is a man in his forties, the women are in their "
    "twenties) with adult faces and adult proportions of about 7 heads tall (horizontally longer "
    "eyes, a defined nose); never childlike.\n"
    "Broadcast-safe, general TV level: natural adult body shapes, fitted everyday clothing and "
    "swimwear (one-piece or bikini) in pool or beach scenes are fine, in any pose or camera angle; "
    "no nudity, no underwear or lingerie, no see-through clothing, nothing explicit.\n"
    "No school uniforms or school clothing.\n"
    "Not resembling any real person or famous character; no text, letters, numbers or logos in the "
    "image."
)


def prompt(opening, layout, people, action, extra=""):
    parts = [opening, STYLE, layout, people, action]
    if extra:
        parts.append(extra)
    parts.append(BASELINE)
    return "\n".join(p.strip() for p in parts if p.strip())


JOBS = [
    # ------------------------------------------------------------ 표지
    {
        "key": "cover",
        "size": "1536x1024",
        "refs": [REF["doctor"], REF["haru"], REF["fly"], REF["bot"]],
        "page": "index.html · textbook.html · dialogue.html",
        "part": "표지",
        "alt": ("밝은 연구실. 가운데 큰 화이트보드에 사람 모양 말과 기계 모양 말을 잇는 완만한 곡선이 "
                "그려져 있고, 주판봇이 사람 말 하나를 집어 들자 초파리 연구원이 곡선의 휘어진 부분을 "
                "가리킨다. 하루는 기계 말을 하나 더 올려 놓고, 박사는 옆에서 지켜본다."),
        "prompt": prompt(
            "Website top cover illustration, wide 16:9.",
            "Layout: a large white magnetic board stands in the center of a bright laboratory. On "
            "the board, a row of small human-shaped magnets on the left and a row of small "
            "machine-shaped magnets on the right are joined by one smooth curved line that bows "
            "gently inward between them. The board has only the magnets and the curve on it.",
            f"Person 1: {BOT}, at the left of the board, lifting one human-shaped magnet off the "
            f"board with a confident expression.\n"
            f"Person 2: {FLY}, next to AbaBot, pointing at the bend of the curve with a doubtful, "
            f"questioning expression.\n"
            f"Person 3: {HARU}, at the right of the board, placing one more machine-shaped magnet "
            f"onto the board, concentrating.\n"
            f"Person 4: {DOCTOR}, standing a little back at the right edge, arms folded, watching "
            f"the board with a calm, approving look.",
            "The scene shows a single idea: the same amount can be produced by trading people for "
            "machines along that curve, and how much the curve bends is what matters.",
        ),
    },
    # ------------------------------------------------------------ 1부
    {
        "key": "part1_bakery",
        "size": "1536x1024",
        "refs": [REF["bot"], REF["haru"], REF["fly"]],
        "page": "textbook.html#ch1 · dialogue.html#ch1",
        "part": "1부 생산함수라는 도구",
        "alt": ("연구실 작업대 위에 작은 빵 공장 모형이 놓여 있다. 왼쪽에 사람 인형 열 개, 가운데에 "
                "기계 모형 다섯 개, 오른쪽에 빵이 담긴 쟁반이 있다. 주판봇이 빵을 세고, 하루는 사람 "
                "인형 하나를 집어 들고 있으며, 초파리 연구원이 기계 쪽을 가리킨다."),
        "prompt": prompt(
            "Illustration, wide 16:9.",
            "Layout: a long laboratory workbench seen from a slightly raised angle. On the bench, a "
            "small tabletop model of a bakery: ten little wooden human figures lined up on the "
            "left, five small machine models in the middle, and a tray of bread loaves on the "
            "right. A thin arrow-shaped wooden marker on the bench points from the figures and "
            "machines toward the bread tray.",
            f"Person 1: {BOT}, at the right end of the bench, counting the loaves on the tray.\n"
            f"Person 2: {HARU}, at the left end, holding one of the little human figures she has "
            f"just lifted off the bench, looking at the gap it left.\n"
            f"Person 3: {FLY}, behind the bench in the middle, gesturing toward the machine models "
            f"as if suggesting adding one more.",
            "The scene shows the idea of a production function: put people and machines in at one "
            "end, bread comes out at the other, and taking one person out leaves a gap.",
        ),
    },
    # ------------------------------------------------------------ 2부
    {
        "key": "part2_cost",
        "size": "1536x1024",
        "refs": [REF["doctor"], REF["sia"], REF["moa"], REF["bot"]],
        "page": "textbook.html#ch6 · dialogue.html#ch6",
        "part": "2부 사람 수는 어떻게 나오나",
        "alt": ("연구실 화이트보드 앞. 보드에는 아래로 내려갔다가 다시 올라오는 U자 곡선이 그려져 있고 "
                "가장 낮은 지점에 작은 동그라미 표시가 있다. 박사가 그 지점을 가리키고, 시아와 모아는 "
                "가격표가 붙은 사람 인형과 기계 모형을 저울에 올려 보고 있다. 주판봇이 주판알을 튕긴다."),
        "prompt": prompt(
            "Illustration, wide 16:9.",
            "Layout: a bright laboratory. On a white board in the background, one U-shaped curve "
            "falls and then rises again, with a small circle marked at its lowest point. In the "
            "foreground on a table stands a simple two-pan balance scale: small human figures with "
            "blank price tags on one pan, small machine models with blank price tags on the other.",
            f"Person 1: {DOCTOR}, at the board, pointing at the marked lowest point of the curve "
            f"while explaining.\n"
            f"Person 2: {SIA}, at the table, lifting one human figure off the balance pan and "
            f"watching the pans tilt.\n"
            f"Person 3: {MOA}, beside her, placing a machine model onto the other pan.\n"
            f"Person 4: {BOT}, at the near corner of the table, flicking the beads of the abacus on "
            f"its chest.",
            "The scene shows the idea of cost minimisation: among all the mixes that make the same "
            "amount, one mix is the cheapest, and it sits at the bottom of that curve.",
            "The price tags and the board are blank, with no writing on them.",
        ),
    },
    # ------------------------------------------------------------ 3부
    {
        "key": "part3_split",
        "size": "1536x1024",
        "refs": [REF["fly"], REF["haru"], REF["doctor"], REF["bot"]],
        "page": "textbook.html#ch11 · dialogue.html#ch12",
        "part": "3부 고령화·AI·이민을 넣으면",
        "alt": ("연구실 분류대 위에 한 덩어리로 쌓여 있던 사람 인형과 기계 모형이 네 개의 쟁반으로 "
                "나뉘어 옮겨지고 있다. 초파리 연구원이 쟁반 하나를 가리키고, 하루가 인형을 옮기며, "
                "박사가 분류 기준을 짚어 준다. 주판봇은 아직 나뉘지 않은 무더기 옆에 서 있다."),
        "prompt": prompt(
            "Illustration, wide 16:9.",
            "Layout: a bright laboratory sorting table seen from a slightly raised angle. On the "
            "left, one undivided heap of small human figures and small machine models piled "
            "together. On the right, four separate shallow trays laid out in a row, each already "
            "holding a few sorted pieces: a tray of plain human figures, a tray of human figures "
            "holding small tools, a tray of sleek glowing machine chips, and a tray of heavy "
            "machine models.",
            f"Person 1: {FLY}, at the right, pointing at one of the four trays with a sharp, "
            f"questioning expression.\n"
            f"Person 2: {HARU}, in the middle, carrying one human figure from the heap toward the "
            f"trays, pausing as if unsure which tray it belongs in.\n"
            f"Person 3: {DOCTOR}, behind the trays, indicating the boundary between two trays with "
            f"an open hand, explaining.\n"
            f"Person 4: {BOT}, at the left beside the undivided heap, looking back and forth "
            f"between the heap and the trays.",
            "The scene shows the idea that one lump labelled 'people' and one lump labelled "
            "'machines' has to be split into finer groups, and that deciding which piece goes into "
            "which tray is a judgement someone has to make.",
            "The trays carry no labels or writing.",
        ),
    },
    # ------------------------------------------------------------ 4부
    {
        "key": "part4_data",
        "size": "1536x1024",
        "refs": [REF["bot"], REF["fly"], REF["sia"], REF["doctor"]],
        "page": "textbook.html#ch19 · dialogue.html#ch19",
        "part": "4부 숫자를 어디서 가져오나",
        "alt": ("연구실에서 자료를 한 표로 합치는 장면. 벽에 주기가 다른 자료 세 묶음이 걸려 있고, "
                "주판봇이 얇은 묶음 한 장을 복사기에 넣어 똑같은 장을 열두 장 뽑아 쌓고 있다. 초파리 "
                "연구원이 그 복사 더미를 가리키며 의심스러운 표정을 짓고, 시아가 원본 묶음의 장수를 "
                "세어 본다. 박사가 뒤에서 지켜본다."),
        "prompt": prompt(
            "Illustration, wide 16:9.",
            "Layout: a bright laboratory data room. On the back wall hang three bundles of blank "
            "record sheets of clearly different thickness: a very thin bundle, a medium bundle and "
            "a thick bundle. In the middle of the room a small copying machine is producing "
            "identical blank sheets, and a tall stack of those identical copies is growing in its "
            "output tray. On the right, one wide empty table waits for the sheets to be laid out "
            "together.",
            f"Person 1: {BOT}, feeding one sheet from the thin bundle into the copier and looking "
            f"pleased at the tall stack of copies coming out.\n"
            f"Person 2: {FLY}, pointing at the stack of identical copies with a narrowed, "
            f"suspicious expression.\n"
            f"Person 3: {SIA}, at the wall, counting the sheets in the thin original bundle on her "
            f"fingers.\n"
            f"Person 4: {DOCTOR}, standing behind them, watching the copier with a serious "
            f"expression.",
            "The scene shows the trap of the fourth part: copying one sheet twelve times makes the "
            "pile look twelve times bigger, but no new information was added.",
            "All record sheets are blank, with no writing, numbers or charts printed on them.",
        ),
    },
]


def main():
    here = pathlib.Path(__file__).parent
    out = here / "jobs.jsonl"
    with out.open("w", encoding="utf-8") as f:
        for job in JOBS:
            f.write(json.dumps(job, ensure_ascii=False) + "\n")
    print(f"{len(JOBS)}장 -> {out}")
    for job in JOBS:
        print(f"  {job['key']:14s} {job['size']}  참고 {len(job['refs'])}장  {job['part']}")


if __name__ == "__main__":
    main()
