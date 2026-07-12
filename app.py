class BIA:
    def __init__(self):
        self.nome = "BIA do Futuro"

        self.base_conhecimento = {
            "python": 
            "Python é uma linguagem de programação de alto nível, "
            "muito utilizada em automação, análise de dados, inteligência artificial e desenvolvimento de sistemas.",

            "machine learning":
            "Machine Learning é uma área da Inteligência Artificial "
            "onde algoritmos aprendem padrões através de dados para realizar previsões ou classificações.",

            "sql":
            "SQL é uma linguagem utilizada para consultar, organizar "
            "e manipular informações armazenadas em bancos de dados.",

            "power bi":
            "Power BI é uma ferramenta de análise de dados da Microsoft "
            "utilizada para criar dashboards e relatórios interativos.",

            "inteligência artificial":
            "Inteligência Artificial é uma área da computação que busca "
            "criar sistemas capazes de executar tarefas que normalmente exigiriam inteligência humana."
        }


    def responder(self, pergunta):

        pergunta = pergunta.lower()

        for assunto, resposta in self.base_conhecimento.items():

            if assunto in pergunta:
                return resposta


        return (
            "Ainda estou aprendendo sobre esse assunto 🤖\n\n"
            "Atualmente consigo ajudar com:\n"
            "- Python\n"
            "- SQL\n"
            "- Power BI\n"
            "- Machine Learning\n"
            "- Inteligência Artificial"
        )


bia = BIA()


print("=" * 50)
print("🤖 BIA DO FUTURO")
print("Assistente Virtual com Inteligência Artificial")
print("=" * 50)

print("\nDigite 'sair' para finalizar a conversa.")


while True:

    pergunta = input("\nVocê: ")

    if pergunta.lower() == "sair":
        print("\nBIA: Até logo! Continue aprendendo tecnologia 🚀")
        break


    resposta = bia.responder(pergunta)

    print("\nBIA:", resposta)