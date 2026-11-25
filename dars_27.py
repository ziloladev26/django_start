import json
import random


def load_questions():
    with open("questions.json", "r", encoding="utf-8") as file:
        return json.load(file)


def fiftiy_fiftiy(answers):
    true_ans = [a for a in answers if a["isTrue"]]
    false_ans = [a for a in answers if not a["isTrue"]]

    random_false = random.choice(false_ans)

    return [true_ans[0], random_false]


def save_score(name, score):
    print("yozilyapti:", name, score)
    with open("reyting.txt", "a") as f:
        f.write(name + "_" + str(score) + "\n")


def show_reyting():
    try:
        with open("reyting.txt", "r") as f:
            lines = f.readlines()

        data = []
        for line in lines:
                if "_" not in line:
                    continue
                name, score = line.strip().split("_")
                data.append((name, int(score)))

        if not data:
            print("reytingda ma`lumot yo`q")
            return

        data.sort(key=lambda x: x[1], reverse=True)

        print("+_____+___________+______+")
        print("{:<2} |{:<8}|{:<4}|".format("N", "ISM", "Ball"))
        print("+_____+__________+______+")

        for i, (name, score) in enumerate(data, 1):
            print(f"|{i:<2}|{name:<8}|{score:<4}|")

        print("+_____+___________+______+")

    except:
        print("fayl topilmadi")


def oyin():
    savollar = load_questions()

    name = input("ismingizni kiriting:")
    score = 0

    for index, q in enumerate(savollar):
        print(f"\nSavol {index + 1}/{len(savollar)}:{q['question']}")

        current_answers = q["answers"]
        harflar = ["A", "B", "C", "D"]
        yordam_ishlatildi = False

        for i, ans in enumerate(current_answers):
            print(f"{harflar[i]}){ans.get('text')}")

        print("h-yordam")

        while True:
            tanlov = input("Javobni tanlang:").lower()

            if tanlov == "h" and not yordam_ishlatildi:
                yordam_ishlatildi = True
                current_answers = fiftiy_fiftiy(current_answers)

                print("\nYordam ishlatildi:")
                for i, ans in enumerate(current_answers):
                    print(f"{harflar[i]}){ans.get('text')}")

                continue

            elif tanlov in ["a", "b", "c", "d"]:
                 tanlov_index = ord(tanlov) - ord('a')

            if tanlov_index < len(current_answers):
                if current_answers[tanlov_index]["isTrue"]:
                    print("To`g`ri!")
                    score += 1
                    break
                else:
                    print("Noto`g`ri!")
                    print(f"Natijangiz:{score}")
                    save_score(name, score)
                    return
            else:
                print("Xato tanlov!")
        else:
            print("Faqat A,B,C,D yoki h kiriting")

        print(f"\nTabriklaymiz!Siz{score}ta to`g`ri topdingiz")
        save_score(name, score)


def menu():
    while True:
        print("\nKIM MILLIONER BO`LISHNI ISTAYDI O`YINIGA XUSH KELIBSIZ")
        print("\nBuyruqni tanlang:")
        print("1-O`yin")
        print("2-Reyting")
        print("0-Chiqish")

        tanlov = input("Tanlang")

        if tanlov == "1":
            oyin()
        elif tanlov == "2":
            show_reyting()
        elif tanlov == "0":
            print("dastur tugadi")
            break
        else:
            print("Noto`g`ri tanlov!")


menu()
