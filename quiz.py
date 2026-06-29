print("Seja bem-vindo ao quiz do JR.!")
answer_user = input("Pressione S/N para começar...")

if answer_user != "S".lower():
    quit()

score = 0    
    
print("Vamos começar!!")
print("quem desenvolveu o Jogo Grand Theft Auto(GTA)?\n (A) Rockstar Games \n (B) Activision \n (C) EA Sports \n (D) Ubsoft")
answer_1 = input("Resposta: ")

if answer_1 == "A":
    print("Resposta Correta!!")
    score = score + 1
else:
    print("Incorreto!!\nAlternativa correta: A")

print(f"{score}/5")
  

print("Quem desenvolveu o jogo Fortnite?\n (A) Rockstar Games \n (B) Epic Games \n (C) Sony \n (D) Nindendo")
answer_2 = input("Sua Resposta: ")

if answer_2 == "B":
    print("Resposta Correta!!")
    score = score + 1
else:
    print("Incorreto!!\nAlternativa correta: B ")

print(f"{score}/5")

print("Quem desenvolveu o jogo Mario?\n (A) Nintendo \n (B) NetEase \n (C) Sony \n (D) Microsoft Gaming")
answer_3 = input("Resposta: ")

if answer_3 == "A":
    print("Resposta Correta!!")
    score = score + 1
else:
    print("Incorreto!!")

print(f"{score}/5")

print("Quem desenvolveu o jogo FIFA?\n (A) Epic Games \n (B) EA Sports \n (C) Nintendo \n (D) Sony")
answer_4 = input("Resposta: ")

if answer_4 == "B":
    print("Resposta Correta!!")
    score = score + 1
else:
    print("Incorreto!!")

print(f"{score}/5")   

print("Quem desenvolveu o jogo God Of War?\n (A) Rockstar Games \n (B) Epic Games \n (C) Sony \n (D) Microsoft Gaming")
answer_5 = input("Resposta: ")

if answer_5 == "C":
    print("Resposta Correta!!")
    score = score + 1
else:
    print("Incorreto!!")

print(f"O Quiz acabou... Sua pontuação foi: {score}/5")

if score == 5:
    print("Parabéns, você é um experto em Games!!")