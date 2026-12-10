"""Gera data/prompts.jsonl a partir dos pares abaixo.

Cada par é o MESMO pedido escrito de forma natural em português (pt) e em
inglês (en) — tradução idiomática, não literal, como um usuário nativo
escreveria. Tamanhos: short (1 frase), medium (1 parágrafo), long (vários
parágrafos / system prompt).

Para adicionar pares, edite PAIRS e rode:  python data/build_prompts.py
"""
import json
from pathlib import Path

PAIRS = [
    # ---------------- programação ----------------
    ("code", "short",
     "Escreva uma função em Python que verifique se uma string é um palíndromo.",
     "Write a Python function that checks whether a string is a palindrome."),
    ("code", "short",
     "Por que esse código dá erro de índice fora do intervalo?",
     "Why does this code throw an index out of range error?"),
    ("code", "medium",
     "Tenho uma API em Node.js com Express que está ficando lenta quando o número de requisições aumenta. "
     "Ela consulta um banco PostgreSQL em quase todas as rotas. Quais são as principais causas prováveis "
     "e como posso investigar e resolver cada uma delas?",
     "I have a Node.js API built with Express that gets slow as the number of requests goes up. "
     "It queries a PostgreSQL database on almost every route. What are the most likely causes, "
     "and how can I investigate and fix each one?"),
    ("code", "medium",
     "Refatore o componente React abaixo para usar hooks em vez de classe, mantendo o mesmo comportamento, "
     "e explique brevemente cada mudança que você fizer.",
     "Refactor the React component below to use hooks instead of a class, keeping the same behavior, "
     "and briefly explain each change you make."),
    ("code", "long",
     "Você é um engenheiro de software sênior revisando um pull request. Analise o código com foco em "
     "legibilidade, desempenho, segurança e cobertura de testes.\n\n"
     "Para cada problema encontrado, indique a linha, a gravidade (baixa, média ou alta) e uma sugestão "
     "concreta de correção. Não comente sobre estilo de formatação, pois isso já é tratado pelo linter.\n\n"
     "No final, escreva um resumo de no máximo cinco linhas dizendo se o pull request pode ser aprovado, "
     "precisa de ajustes ou deve ser rejeitado, e justifique sua decisão.",
     "You are a senior software engineer reviewing a pull request. Analyze the code with a focus on "
     "readability, performance, security, and test coverage.\n\n"
     "For each issue you find, give the line, the severity (low, medium, or high), and a concrete "
     "suggestion for fixing it. Don't comment on formatting style, since the linter already handles that.\n\n"
     "At the end, write a summary of no more than five lines saying whether the pull request can be "
     "approved, needs changes, or should be rejected, and justify your decision."),
    ("code", "long",
     "Preciso criar um script que leia todos os arquivos CSV de uma pasta, junte tudo em uma única tabela, "
     "remova linhas duplicadas e salve o resultado em um arquivo Excel com uma aba por mês, usando a coluna "
     "\"data_venda\" para separar.\n\n"
     "Os arquivos às vezes vêm com codificação diferente (UTF-8 ou Latin-1) e com separador de vírgula ou "
     "ponto e vírgula. Trate esses casos automaticamente. Use pandas e deixe o código bem comentado, porque "
     "outra pessoa da equipe vai manter o script depois.",
     "I need to build a script that reads every CSV file in a folder, combines them into a single table, "
     "removes duplicate rows, and saves the result to an Excel file with one sheet per month, using the "
     "\"sale_date\" column to split them.\n\n"
     "The files sometimes come in different encodings (UTF-8 or Latin-1) and use either a comma or a "
     "semicolon as the separator. Handle these cases automatically. Use pandas and comment the code well, "
     "because someone else on the team will maintain the script later."),

    # ---------------- escrita / marketing ----------------
    ("writing", "short",
     "Crie cinco opções de título para um post sobre produtividade no trabalho remoto.",
     "Come up with five title options for a post about productivity when working remotely."),
    ("writing", "short",
     "Reescreva este parágrafo em um tom mais formal.",
     "Rewrite this paragraph in a more formal tone."),
    ("writing", "medium",
     "Escreva um e-mail curto para um cliente avisando que a entrega do projeto vai atrasar uma semana "
     "por causa de um problema com um fornecedor. Peça desculpas, explique o que estamos fazendo para "
     "resolver e ofereça uma reunião para alinhar os próximos passos.",
     "Write a short email to a client letting them know the project delivery will be delayed by a week "
     "because of a problem with a supplier. Apologize, explain what we're doing to fix it, and offer a "
     "meeting to align on next steps."),
    ("writing", "medium",
     "Crie uma legenda para o Instagram anunciando o lançamento do nosso novo curso online de finanças "
     "pessoais. O público é formado por jovens adultos que estão começando a investir. Use uma linguagem "
     "leve, inclua uma chamada para ação e no máximo três hashtags.",
     "Write an Instagram caption announcing the launch of our new online personal finance course. "
     "The audience is young adults who are just starting to invest. Keep the language light, include a "
     "call to action, and use no more than three hashtags."),
    ("writing", "long",
     "Atue como redator publicitário de uma marca de café especial. Escreva a descrição de produto para "
     "a página de vendas de um café arábica cultivado no sul de Minas Gerais, com notas de chocolate, "
     "caramelo e frutas vermelhas.\n\n"
     "O texto deve ter entre 120 e 150 palavras, despertar os sentidos do leitor e destacar a origem, o "
     "processo de torra artesanal e o cuidado com os produtores. Evite clichês como \"o melhor café do "
     "mundo\". Termine com uma frase que convide o leitor a experimentar.",
     "Act as a copywriter for a specialty coffee brand. Write the product description for the sales page "
     "of an Arabica coffee grown in southern Minas Gerais, with notes of chocolate, caramel, and red berries.\n\n"
     "The text should be between 120 and 150 words, appeal to the reader's senses, and highlight the origin, "
     "the small-batch roasting process, and the care for the growers. Avoid clichés like \"the best coffee "
     "in the world.\" End with a sentence that invites the reader to try it."),

    # ---------------- análise / dados ----------------
    ("analysis", "short",
     "Resuma os principais pontos deste relatório em tópicos.",
     "Summarize the key points of this report as bullet points."),
    ("analysis", "short",
     "Qual é a diferença entre média e mediana, e quando usar cada uma?",
     "What's the difference between the mean and the median, and when should you use each?"),
    ("analysis", "medium",
     "Analise os dados de vendas trimestrais abaixo e identifique tendências, sazonalidade e possíveis "
     "anomalias. Depois, sugira três hipóteses que expliquem a queda no terceiro trimestre e indique quais "
     "dados adicionais seriam necessários para testar cada uma.",
     "Analyze the quarterly sales data below and identify trends, seasonality, and possible anomalies. "
     "Then suggest three hypotheses that could explain the drop in the third quarter and say what "
     "additional data would be needed to test each one."),
    ("analysis", "medium",
     "Compare as vantagens e desvantagens de usar uma planilha compartilhada versus um sistema de CRM para "
     "uma pequena empresa com cinco vendedores. Apresente a resposta em uma tabela e termine com uma "
     "recomendação.",
     "Compare the pros and cons of using a shared spreadsheet versus a CRM system for a small company with "
     "five salespeople. Present the answer as a table and finish with a recommendation."),
    ("analysis", "long",
     "Você é um analista de dados ajudando o time de produto. Recebemos as respostas de uma pesquisa de "
     "satisfação com cerca de 800 comentários abertos de usuários do nosso aplicativo.\n\n"
     "Classifique cada comentário em uma das seguintes categorias: usabilidade, desempenho, preço, suporte "
     "ou outros. Também indique se o sentimento é positivo, neutro ou negativo.\n\n"
     "Depois da classificação, gere um resumo executivo com os três problemas mais citados, exemplos de "
     "comentários representativos e sugestões de melhorias priorizadas por impacto e esforço.",
     "You are a data analyst helping the product team. We received the responses to a satisfaction survey "
     "with about 800 open-ended comments from users of our app.\n\n"
     "Classify each comment into one of the following categories: usability, performance, pricing, support, "
     "or other. Also indicate whether the sentiment is positive, neutral, or negative.\n\n"
     "After classifying them, produce an executive summary with the three most frequently mentioned problems, "
     "representative example comments, and improvement suggestions prioritized by impact and effort."),

    # ---------------- negócios / atendimento ----------------
    ("business", "short",
     "Como faço para cancelar minha assinatura?",
     "How do I cancel my subscription?"),
    ("business", "short",
     "Monte uma pauta para uma reunião de planejamento de 30 minutos.",
     "Put together an agenda for a 30-minute planning meeting."),
    ("business", "medium",
     "Estou abrindo uma pequena padaria no meu bairro. Quais são os principais custos fixos e variáveis que "
     "devo considerar no plano de negócios, e como posso estimar o ponto de equilíbrio nos primeiros seis "
     "meses?",
     "I'm opening a small bakery in my neighborhood. What are the main fixed and variable costs I should "
     "include in the business plan, and how can I estimate the break-even point for the first six months?"),
    ("business", "medium",
     "Escreva uma resposta educada para um cliente que reclamou nas redes sociais que o produto chegou "
     "quebrado. Reconheça o problema, peça desculpas e informe que vamos enviar um novo item sem custo.",
     "Write a polite reply to a customer who complained on social media that their product arrived broken. "
     "Acknowledge the problem, apologize, and let them know we'll send a replacement at no cost."),
    ("business", "long",
     "Você é o assistente virtual de atendimento de uma operadora de internet. Responda sempre em linguagem "
     "simples, com frases curtas e de forma cordial.\n\n"
     "Se o cliente relatar lentidão ou queda de conexão, primeiro peça para ele reiniciar o roteador e "
     "verificar os cabos. Se o problema continuar, colete o número do contrato e o endereço, e abra um "
     "chamado técnico.\n\n"
     "Nunca prometa prazos de visita técnica, nunca ofereça descontos sem autorização e, se o cliente pedir "
     "para cancelar o serviço, transfira a conversa para um atendente humano.",
     "You are the virtual customer service assistant for an internet provider. Always reply in simple "
     "language, with short sentences, and in a friendly way.\n\n"
     "If the customer reports slow speeds or a dropped connection, first ask them to restart the router and "
     "check the cables. If the problem persists, collect the contract number and the address, and open a "
     "technical support ticket.\n\n"
     "Never promise dates for a technician visit, never offer discounts without authorization, and if the "
     "customer asks to cancel the service, transfer the conversation to a human agent."),

    # ---------------- educação / explicação ----------------
    ("education", "short",
     "Explique o que é inflação como se eu tivesse dez anos.",
     "Explain what inflation is as if I were ten years old."),
    ("education", "short",
     "Quais foram as principais causas da Revolução Francesa?",
     "What were the main causes of the French Revolution?"),
    ("education", "medium",
     "Crie um plano de estudos de quatro semanas para alguém que quer aprender os fundamentos de "
     "aprendizado de máquina, dedicando uma hora por dia. Inclua tópicos, exercícios práticos e recursos "
     "gratuitos para cada semana.",
     "Create a four-week study plan for someone who wants to learn the fundamentals of machine learning, "
     "spending one hour a day. Include topics, hands-on exercises, and free resources for each week."),
    ("education", "medium",
     "Elabore dez questões de múltipla escolha sobre fotossíntese para alunos do oitavo ano, com quatro "
     "alternativas cada e o gabarito no final.",
     "Write ten multiple-choice questions about photosynthesis for eighth-grade students, with four options "
     "each and the answer key at the end."),
    ("education", "long",
     "Você é um tutor paciente de matemática. O aluno vai enviar problemas de álgebra e você deve ajudá-lo "
     "a chegar à resposta sozinho.\n\n"
     "Não entregue a solução completa de imediato. Faça perguntas que levem o aluno ao próximo passo, "
     "aponte erros com gentileza e explique o raciocínio por trás de cada regra quando ele tiver dúvidas.\n\n"
     "Se o aluno errar o mesmo tipo de passo três vezes, mostre um exemplo parecido resolvido passo a passo "
     "e depois peça para ele tentar de novo o problema original.",
     "You are a patient math tutor. The student will send algebra problems, and you should help them reach "
     "the answer on their own.\n\n"
     "Don't hand over the full solution right away. Ask questions that lead the student to the next step, "
     "point out mistakes gently, and explain the reasoning behind each rule when they're unsure.\n\n"
     "If the student gets the same kind of step wrong three times, show a similar example solved step by "
     "step, and then ask them to try the original problem again."),

    # ---------------- conversa / dia a dia ----------------
    ("casual", "short",
     "Me dá uma ideia de jantar rápido com frango e legumes.",
     "Give me an idea for a quick dinner with chicken and vegetables."),
    ("casual", "short",
     "Qual filme você recomenda para assistir com a família hoje à noite?",
     "What movie would you recommend watching with the family tonight?"),
    ("casual", "medium",
     "Vou viajar para Lisboa por cinco dias em outubro com minha esposa. Gostamos de comer bem, caminhar "
     "pela cidade e visitar museus, mas não curtimos baladas. Monte um roteiro dia a dia com sugestões de "
     "bairros e restaurantes.",
     "I'm traveling to Lisbon for five days in October with my wife. We like eating well, walking around "
     "the city, and visiting museums, but we're not into nightclubs. Put together a day-by-day itinerary "
     "with neighborhood and restaurant suggestions."),
    ("casual", "medium",
     "Meu cachorro de dois anos começou a latir muito quando fica sozinho em casa. O que pode estar "
     "causando isso e o que posso fazer para ajudá-lo a ficar mais tranquilo?",
     "My two-year-old dog has started barking a lot when he's home alone. What could be causing this, "
     "and what can I do to help him feel calmer?"),
    ("casual", "long",
     "Quero começar a correr, mas nunca pratiquei esporte com regularidade. Tenho 38 anos, trabalho "
     "sentado o dia todo e estou um pouco acima do peso.\n\n"
     "Monte um plano de oito semanas para eu conseguir correr cinco quilômetros sem parar, com três treinos "
     "por semana. Explique como aquecer, como saber se estou exagerando e o que fazer se sentir dor no "
     "joelho.\n\n"
     "Também gostaria de algumas dicas de alimentação simples para os dias de treino, sem precisar seguir "
     "uma dieta rígida.",
     "I want to start running, but I've never exercised regularly. I'm 38, I sit at a desk all day, and "
     "I'm a bit overweight.\n\n"
     "Put together an eight-week plan to get me running five kilometers without stopping, with three "
     "workouts a week. Explain how to warm up, how to tell if I'm overdoing it, and what to do if my knee "
     "starts to hurt.\n\n"
     "I'd also like some simple eating tips for training days, without having to follow a strict diet."),
]


def main() -> None:
    out = Path(__file__).with_name("prompts.jsonl")
    with out.open("w", encoding="utf-8") as f:
        for i, (cat, size, pt, en) in enumerate(PAIRS, start=1):
            pid = f"{cat}-{i:02d}"
            for lang, text in (("pt", pt), ("en", en)):
                f.write(json.dumps({"pair_id": pid, "category": cat, "size": size,
                                    "lang": lang, "text": text}, ensure_ascii=False) + "\n")
    print(f"{len(PAIRS)} pares -> {out}")


if __name__ == "__main__":
    main()
