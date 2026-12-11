"""Gera data/prompts_psicologia.jsonl: pares PT/EN do uso de LLMs por psicólogos.

Duas frentes:
  - psi_clinico:  revisão/resumo de anotações de atendimento e dúvidas clínicas.
  - psi_pesquisa: pedidos típicos de pesquisa científica (análise de artigos, dados).
(Os textos científicos em si vêm de resumos reais do SciELO: src/fetch_scielo.py.)

TODAS AS ANOTAÇÕES CLÍNICAS SÃO FICTÍCIAS, escritas para este estudo. Não há dados
de pacientes reais. Nunca use anotações reais de atendimento em ferramentas de IA
sem considerar o sigilo profissional e a LGPD.

Arquivo separado de build_prompts.py para não interferir no corpus geral.
Uso:  python data/build_prompts_psicologia.py
"""
import json
from pathlib import Path

NOTE1_PT = (
    "Anotação de sessão (fictícia)\n"
    "Paciente: M., 34 anos, sexo feminino. Sessão 12.\n\n"
    "Paciente chega pontualmente, com aparência cuidada, porém refere cansaço intenso ao longo da "
    "semana. Relata dificuldade para iniciar o sono e despertares frequentes durante a madrugada, "
    "acompanhados de pensamentos repetitivos sobre o desempenho no trabalho. Menciona que a nova "
    "chefia tem feito cobranças em público, o que a deixa envergonhada e com medo de ser demitida. "
    "Identifica sintomas físicos de ansiedade, como taquicardia e tensão muscular, principalmente "
    "aos domingos à noite.\n\n"
    "Retomamos o registro de pensamentos combinado na sessão anterior. Paciente trouxe três "
    "situações anotadas e conseguiu identificar o pensamento automático \"vou falhar e todos vão "
    "perceber\" em duas delas. Trabalhamos a busca de evidências a favor e contra esse pensamento, "
    "e ela reconheceu que recebeu elogios recentes de colegas. Demonstrou alívio ao perceber o "
    "padrão de catastrofização.\n\n"
    "Relata melhora no relacionamento com a irmã após a conversa sugerida há duas semanas. Nega "
    "ideação suicida. Mantém atividade física duas vezes por semana.\n\n"
    "Conduta: manter o registro de pensamentos, introduzir técnica de respiração diafragmática "
    "antes de dormir e avaliar, nas próximas sessões, a possibilidade de encaminhamento para "
    "avaliação psiquiátrica caso a insônia persista."
)
NOTE1_EN = (
    "Session note (fictional)\n"
    "Client: M., 34 years old, female. Session 12.\n\n"
    "The client arrives on time, well groomed, but reports intense fatigue throughout the week. "
    "She describes difficulty falling asleep and frequent awakenings during the night, along with "
    "repetitive thoughts about her performance at work. She mentions that her new manager has been "
    "criticizing her in public, which leaves her embarrassed and afraid of being fired. She "
    "identifies physical symptoms of anxiety, such as a racing heart and muscle tension, especially "
    "on Sunday evenings.\n\n"
    "We went back to the thought record agreed on in the previous session. The client brought three "
    "situations she had written down and was able to identify the automatic thought \"I'm going to "
    "fail and everyone will notice\" in two of them. We worked on looking for evidence for and "
    "against this thought, and she acknowledged that she had recently received praise from "
    "colleagues. She showed relief when she recognized the pattern of catastrophizing.\n\n"
    "She reports an improvement in her relationship with her sister after the conversation suggested "
    "two weeks ago. She denies suicidal ideation. She continues to exercise twice a week.\n\n"
    "Plan: continue the thought record, introduce diaphragmatic breathing before bed, and assess in "
    "upcoming sessions whether to refer her for a psychiatric evaluation if the insomnia persists."
)

NOTE2_PT = (
    "Anotações de atendimento (fictícias) — adolescente, 15 anos, sexo masculino. Sessões 3 a 5.\n\n"
    "Sessão 3: chega acompanhado da mãe, que relata recusa escolar há cerca de dois meses. O "
    "adolescente permanece calado na maior parte do tempo, responde com monossílabos e evita contato "
    "visual. Ao final, comenta que \"a escola não serve para nada\".\n\n"
    "Sessão 4: mais participativo. Fala sobre jogos online e sobre um amigo que mudou de cidade no "
    "início do ano. Ao abordar a escola, relata episódios de exclusão em grupo de mensagens da turma "
    "e apelidos relacionados à aparência. Diz que sente dor de barriga nas manhãs de segunda-feira.\n\n"
    "Sessão 5: aceita desenhar a planta da escola e marca os lugares onde se sente mais inseguro "
    "(pátio e corredor do segundo andar). Concorda com a proposta de uma conversa conjunta com a "
    "coordenação pedagógica, desde que não seja exposto diante dos colegas.\n\n"
    "Hipóteses em investigação: sintomas ansiosos associados a situação de bullying; avaliar humor "
    "deprimido. Próximos passos: contato com a escola, com autorização dos responsáveis, e "
    "orientação familiar."
)
NOTE2_EN = (
    "Session notes (fictional) — adolescent, 15 years old, male. Sessions 3 to 5.\n\n"
    "Session 3: he arrives with his mother, who reports that he has been refusing to go to school for "
    "about two months. The adolescent stays quiet most of the time, answers in single words, and "
    "avoids eye contact. At the end, he says that \"school is pointless.\"\n\n"
    "Session 4: more engaged. He talks about online games and about a friend who moved to another "
    "city at the beginning of the year. When school comes up, he describes being left out of the "
    "class group chat and being called names related to his appearance. He says he gets stomachaches "
    "on Monday mornings.\n\n"
    "Session 5: he agrees to draw a map of the school and marks the places where he feels least safe "
    "(the courtyard and the second-floor hallway). He agrees to a joint meeting with the school "
    "coordinator, as long as he isn't exposed in front of his classmates.\n\n"
    "Working hypotheses: anxiety symptoms associated with bullying; assess for depressed mood. Next "
    "steps: contact the school, with his parents' permission, and provide family guidance."
)

INTERVIEWS_PT = (
    "Trechos de entrevistas (fictícios) com profissionais de saúde mental da atenção básica:\n\n"
    "P1: \"A gente atende muito mais do que consegue. A fila de espera para psicoterapia passa de "
    "seis meses, então acabamos fazendo grupos para dar conta.\"\n"
    "P2: \"O trabalho em equipe ajuda, mas falta tempo para discutir os casos. As reuniões de "
    "matriciamento viram só repasse de encaminhamentos.\"\n"
    "P3: \"Depois da pandemia, chegaram muitos jovens com crises de ansiedade e automutilação. "
    "Nem sempre a rede consegue absorver.\"\n"
    "P4: \"Eu sinto que o vínculo com a comunidade é o que sustenta o cuidado, mais do que qualquer "
    "protocolo.\""
)
INTERVIEWS_EN = (
    "Interview excerpts (fictional) with mental health professionals in primary care:\n\n"
    "P1: \"We see far more people than we can handle. The waiting list for psychotherapy is over six "
    "months long, so we end up running groups to cope.\"\n"
    "P2: \"Teamwork helps, but there's no time to discuss cases. The collaborative care meetings "
    "turn into just passing along referrals.\"\n"
    "P3: \"After the pandemic, a lot of young people came in with anxiety attacks and self-harm. The "
    "network can't always take them in.\"\n"
    "P4: \"I feel that the bond with the community is what sustains care, more than any protocol.\""
)

PAIRS = [
    # ---------------- clínica ----------------
    ("psi_clinico", "short",
     "Resuma esta anotação de sessão em até cinco tópicos, sem incluir dados que identifiquem o paciente.",
     "Summarize this session note in no more than five bullet points, without including any details "
     "that could identify the client."),
    ("psi_clinico", "short",
     "Quais técnicas da terapia cognitivo-comportamental são indicadas para o transtorno de ansiedade "
     "generalizada?",
     "Which cognitive behavioral therapy techniques are recommended for generalized anxiety disorder?"),
    ("psi_clinico", "medium",
     "Organize as anotações abaixo no formato de registro documental do atendimento, com as seções: "
     "identificação da demanda, procedimentos utilizados, evolução do caso e encaminhamentos. Use "
     "linguagem técnica, objetiva e sem juízos de valor.",
     "Organize the notes below into a clinical record format with the following sections: presenting "
     "concern, procedures used, case progress, and referrals. Use technical, objective language "
     "without value judgments."),
    ("psi_clinico", "medium",
     "Escreva um texto psicoeducativo curto para entregar a uma paciente adulta com insônia "
     "associada à ansiedade, explicando o que é higiene do sono e sugerindo cinco hábitos práticos. "
     "Use linguagem acolhedora e acessível, sem termos técnicos.",
     "Write a short psychoeducational handout for an adult client with anxiety-related insomnia, "
     "explaining what sleep hygiene is and suggesting five practical habits. Use warm, accessible "
     "language without technical terms."),
    ("psi_clinico", "long",
     NOTE1_PT + "\n\nCom base na anotação acima, faça um resumo da evolução da paciente, destaque os "
     "pontos de atenção clínica e sugira temas para as próximas sessões.",
     NOTE1_EN + "\n\nBased on the note above, summarize the client's progress, highlight the points that "
     "need clinical attention, and suggest topics for the next sessions."),
    ("psi_clinico", "long",
     NOTE2_PT + "\n\nAjude-me a preparar a supervisão deste caso: sintetize as informações das três "
     "sessões, liste as hipóteses que precisam ser investigadas e indique quais instrumentos de "
     "avaliação poderiam ser úteis.",
     NOTE2_EN + "\n\nHelp me prepare for supervision on this case: synthesize the information from the "
     "three sessions, list the hypotheses that need to be investigated, and suggest which assessment "
     "tools could be useful."),
    # ---------------- pesquisa ----------------
    ("psi_pesquisa", "short",
     "Explique a diferença entre validade de construto e validade de critério em instrumentos "
     "psicométricos.",
     "Explain the difference between construct validity and criterion validity in psychometric "
     "instruments."),
    ("psi_pesquisa", "medium",
     "Analise criticamente o método do artigo abaixo: desenho do estudo, características da amostra, "
     "instrumentos utilizados, procedimentos de análise de dados e principais limitações. Indique se "
     "as conclusões são sustentadas pelos resultados apresentados.",
     "Critically analyze the method of the article below: study design, sample characteristics, "
     "instruments used, data analysis procedures, and main limitations. Indicate whether the "
     "conclusions are supported by the results presented."),
    ("psi_pesquisa", "long",
     INTERVIEWS_PT + "\n\nRealize uma análise temática preliminar desses trechos, seguindo as etapas "
     "propostas por Braun e Clarke. Gere códigos iniciais, agrupe-os em temas candidatos e apresente "
     "para cada tema uma definição breve e as falas que o sustentam.",
     INTERVIEWS_EN + "\n\nCarry out a preliminary thematic analysis of these excerpts, following the "
     "steps proposed by Braun and Clarke. Generate initial codes, group them into candidate themes, and "
     "for each theme give a brief definition and the quotes that support it."),
    ("psi_pesquisa", "long",
     "Estou conduzindo uma revisão sistemática sobre intervenções baseadas em mindfulness para "
     "redução de sintomas depressivos em universitários. Elabore o protocolo de busca seguindo as "
     "diretrizes PRISMA.\n\n"
     "Inclua a pergunta de pesquisa no formato PICO, os descritores em português e inglês para as "
     "bases SciELO, PubMed e PsycINFO, os critérios de inclusão e exclusão, e as etapas de triagem "
     "por título, resumo e texto completo.\n\n"
     "Por fim, sugira uma forma de avaliar o risco de viés dos ensaios clínicos incluídos.",
     "I'm conducting a systematic review of mindfulness-based interventions for reducing depressive "
     "symptoms in college students. Draft the search protocol following the PRISMA guidelines.\n\n"
     "Include the research question in PICO format, the search terms in Portuguese and English for the "
     "SciELO, PubMed, and PsycINFO databases, the inclusion and exclusion criteria, and the screening "
     "stages by title, abstract, and full text.\n\n"
     "Finally, suggest a way to assess the risk of bias of the included clinical trials."),
]


def main() -> None:
    out = Path(__file__).with_name("prompts_psicologia.jsonl")
    with out.open("w", encoding="utf-8") as f:
        for i, (cat, size, pt, en) in enumerate(PAIRS, start=1):
            pid = f"{cat}-{i:02d}"
            for lang, text in (("pt", pt), ("en", en)):
                f.write(json.dumps({"pair_id": pid, "corpus": "psicologia", "category": cat,
                                    "size": size, "lang": lang, "text": text},
                                   ensure_ascii=False) + "\n")
    print(f"{len(PAIRS)} pares -> {out}")


if __name__ == "__main__":
    main()
