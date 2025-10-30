import json
from pathlib import Path

# 1 - Singleton
class QuizManager:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(QuizManager, cls).__new__(cls)
            cls._instance.load_questions()
        return cls._instance

    def load_questions(self):
        caminho = Path("quiz.json")
        with open(caminho, "r", encoding="utf-8") as file:
            self.quiz_data = json.load(file)["quiz"]["perguntas"]

    def get_questions(self):
        return self.quiz_data


# 2 - Factory
class PerguntaFactory:
    @staticmethod
    def create_question(data):
        return Pergunta(data)

# Classe Pergunta
class Pergunta:
    def __init__(self, data):
        self.pergunta = data["pergunta"]
        self.dificuldade = data["dificuldade"]
        self.alternativas = data["alternativas"]

    def exibir(self):
        print(f"\n[Dificuldade {self.dificuldade}] {self.pergunta}")
        for i, opcao in enumerate(self.alternativas, 1):
            print(f"{i}. {opcao['alt']}")


class Quiz:
    def __init__(self):
        self.manager = QuizManager()
        self.perguntas = self.manager.get_questions()

    def run(self):
        for dados in self.perguntas:
            pergunta = PerguntaFactory.create_question(dados)
            pergunta.exibir()


if __name__ == "__main__":
    quiz = Quiz()
    quiz.run()
