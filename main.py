import random
def question_game():
    questions={
        "Günəş sistemində ən böyük planet hansıdır?  A)Mars B)Yupiter C)Saturn D)Neptun":"B",
        "Su hansı temperaturda qaynamağa başlayır?   A)50°C B)90°C C)100°C D)120°C":"C",
        "“Romeo və Cülyetta” əsərinin müəllifi kimdir?  A)Tolstoy B)Hüqo C)Şekspir D)London":"C",
        "İnsan bədənində neçə cüt qabırğa var?   A)10 B)11 C)12 D)14":"C",
        "Dünyanın ən uzun çayı hansıdır?  A)Nil B)Amazon C)Yangtze D)Missisipi":"A",
        "Kompüterin “beyni” hansı hissədir?  A) RAM B) CPU C) ROM D) Hard disk":"B",
        "H₂O hansı maddəni ifadə edir?  A) Oksigen B) Hidrogen C) Su D) Karbon qazı": "B",
        "Azərbaycan müstəqilliyini hansı ildə bərpa edib?  A) 1989 B) 1990 C) 1991 D) 1993": "C",
        "Dünyanın ən böyük okeanı hansıdır?  A) Hind B) Atlantik C) Arktika D) Sakit": "D",
        "Fotosintez zamanı bitkilər hansı qazı udur? A) Oksigen B) Hidrogen C) Helium D) CO₂": "D",
        }
    print("Welcome to the Milyoner game!")
    i=0
    while i<10:
        i+=1
        question = random.choice(list(questions.keys()))
        right_answer = questions[question]
        print(f"Question: {question}")
        while True:
            try:
                answer = input("Enter your answer").strip()
                if answer.lower() == right_answer.lower():
                    print("Congratulations!")
                    break
                else:
                    raise ValueError("Wrong answer!")
            except Exception as e:
                print(e)
question_game()