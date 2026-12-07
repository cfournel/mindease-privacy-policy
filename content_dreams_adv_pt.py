# -*- coding: utf-8 -*-
"""Advanced dreams guide pages in Brazilian Portuguese (pt-BR, "você").

Translated from EN["guides"][...] / FR["guides"][...] in content.py: dream_journal, mild, wbtb, ssild,
reality_checks, hypnosis_lucid, tlr, lucid_risks. Same structure, same {Sn} markers and sources; same
wording rules as the beginner pages in content_dreams_i18n.py (_pt): lucid dreams are trained, never
promised, and hypnosis is never said to make them more likely than the same technique without it.
"""


def add(PT, sources, cta):
    PT["guides"]["dream_journal"] = {
        "slug": "diario-de-sonhos-metodo",
        "nav": "O diário de sonhos",
        "card": "O diário de sonhos a fundo: como manter um que dure, e o que os estudos encontraram.",
        "title": "Diário de sonhos: método e evidências | Onira",
        "desc": "Como manter um diário de sonhos que funcione: o que escrever, quando, papel ou celular, e o que "
                "os estudos encontraram sobre lembrar dos sonhos. Com fontes.",
        "h1": "O diário de sonhos: método e evidências",
        "lede": "O diário de sonhos é a ferramenta mais simples da pesquisa sobre sonhos, e a que tem os "
                "resultados mais claros. Esta página explica como manter um, o que os estudos encontraram e até "
                "onde vão as suas conclusões.",
        "answer": "Deixe um caderno ou uma nota no celular ao alcance da cama e escreva toda manhã antes de se "
                  "levantar: primeiro os detalhes (imagens, lugares, pessoas, sensações), depois a história, "
                  "depois um título curto. Escreva “nenhum sonho” nas manhãs em branco. Num estudo com 285 "
                  "pessoas, duas semanas de diário aumentaram a lembrança em quem se lembrava de poucos ou de "
                  "alguns sonhos, mas não em quem já se lembrava de muitos {S1}.",
        "level": "advanced",
        "parent": "remember_dreams",
        "sources": sources("S1", "S2", "S3", "S7"),
        "cta": cta,
        "sections": [
            ("Por que um diário funciona",
             ["Todo mundo sonha; o que muda é quanto do sonho sobrevive ao despertar. Lembrar depende sobretudo "
              "da atenção aos sonhos e do que acontece nos primeiros segundos depois de acordar. O diário age "
              "nas duas coisas: dá à manhã uma primeira tarefa fixa e diz à sua mente, noite após noite, que os "
              "sonhos valem a pena ser guardados.",
              "Só a atenção já faz alguma coisa. Em estudos mais antigos, simplesmente incentivar as pessoas a "
              "lembrar dos sonhos bastava para aumentar a lembrança {S3}. Escrever toda manhã transforma esse "
              "incentivo num hábito, e é esse hábito que os estudos com diário mediram {S1, S2}."],
             []),
            ("Método",
             ["Os passos abaixo são a prática padrão da pesquisa sobre lembrança de sonhos e de quem mantém um "
              "diário há anos. Eles não foram testados um a um num ensaio; cada um decorre do motivo pelo qual "
              "os sonhos somem."],
             ["Prepare tudo na noite anterior. Caderno aberto com uma caneta em cima, ou o aplicativo de notas "
              "pronto no celular, ao alcance sem precisar se levantar. Ao se acomodar, diga a si mesmo uma vez, "
              "de forma simples, que vai lembrar dos seus sonhos.",
              "Ao acordar, fique imóvel. Olhos fechados, corpo parado, deixe a última imagem voltar e então siga "
              "o fio de trás para frente: o que veio antes disso, e antes ainda.",
              "Escreva primeiro, antes de qualquer outra coisa. Antes do banheiro, antes de uma única mensagem. O "
              "mesmo momento toda manhã torna isso automático.",
              "Os detalhes antes da história. Anote as imagens, os lugares, as pessoas, as cores, as palavras que "
              "você ouviu e a sensação do sonho. No começo, o que você tem são fragmentos, e anotá-los muitas "
              "vezes traz a história de volta.",
              "Depois a história, no presente: “Estou num trem, a estação não tem nome.” Escrever como se ainda "
              "estivesse acontecendo faz você descrever a cena em vez de resumi-la.",
              "Coloque uma data, um título curto e algumas etiquetas: lugares, pessoas, climas, tudo o que se "
              "repete. O título permite reencontrar um sonho; as etiquetas mostram padrões ao longo das semanas.",
              "Nas manhãs em branco, escreva “nenhum sonho” e a data mesmo assim, talvez com como você dormiu. "
              "Isso mantém o hábito e a atenção, que são a base do efeito do diário."]),
            ("Etiquetas e sinais de sonho",
             ["Depois de algumas semanas, leia as suas etiquetas. Talvez você encontre lugares, pessoas ou "
              "situações que voltam: a escola antiga, uma casa com cômodos demais, um telefone que não completa "
              "a ligação. Esses elementos recorrentes costumam ser chamados de sinais de sonho.",
              "Eles importam se você tem curiosidade pelo sonho lúcido. A técnica mais estudada, a "
              "[MILD](/pt/guias/tecnica-mild-sonho-lucido/), pede que você se imagine de volta num sonho, "
              "percebendo algo estranho; os seus próprios sinais de sonho são os candidatos naturais. E lembrar "
              "bem dos sonhos em geral foi um dos fatores que previam o sucesso com as técnicas de sonho lúcido "
              "no maior estudo feito até agora {S7}. O diário não é uma técnica de sonho lúcido em si, mas "
              "costuma ser por onde esse caminho começa."],
             []),
            ("Papel, celular ou voz",
             ["O papel tem uma vantagem: nenhuma tela, então nada mais disputa a sua atenção no primeiro minuto. O "
              "celular está sempre à mão, mas as notificações são exatamente o tipo de coisa que puxa a mente "
              "para o dia e empurra o sonho para fora; se usar o celular, abra a nota antes de qualquer outra "
              "coisa.",
              "Ditar funciona bem quando você ainda está meio dormindo: grave uma mensagem de voz com as "
              "palavras-chave e a história, e passe para o papel mais tarde, durante o dia. Seja qual for a sua "
              "escolha, mantenha a mesma ferramenta e o mesmo momento toda manhã, para que a rotina não exija "
              "nenhuma decisão."],
             []),
            ("Manter o diário só para você",
             ["Um diário de sonhos é íntimo. Os sonhos trazem com frequência pessoas que você conhece, cenas "
              "constrangedoras, violência, morte ou quedas; isso é material comum de sonho, não sinal de que algo "
              "está errado. Guarde o diário onde só você leia, e se o seu aplicativo de notas sincroniza na "
              "internet, saiba para onde ele vai.",
              "Você não deve uma interpretação a ninguém. Sonhos não são previsões nem mensagens, e nenhum "
              "dicionário de sonhos pode dizer o que os seus significam. Se quiser, acrescente uma linha sobre o "
              "que um sonho lembrou a você; quem julga isso é você."],
             []),
            ("Evidências",
             ["O estudo principal comparou questionários e diários como formas de medir a lembrança dos sonhos. "
              "Entre os resultados: em 285 participantes, manter um diário de sonhos por duas semanas aumentou a "
              "lembrança em quem se lembrava de poucos ou de alguns sonhos. Em quem já se lembrava de muitos, o "
              "diário não aumentou a lembrança {S1}.",
              "Um estudo mais recente sobre a mesma questão encontrou o mesmo “efeito diário” ao longo de quatro "
              "semanas de anotações. Ele também constatou que o efeito tende a diminuir depois da primeira "
              "semana, quando a motivação cai {S2}.",
              "Estudos mais antigos mostraram que só o incentivo já aumentava a lembrança (Halliday, 1992; "
              "Redfering e Keller, 1974). Nós os conhecemos por uma revisão posterior, e não pelos artigos "
              "originais {S3}."],
             []),
            ("Limites",
             ["Os estudos com diário duraram de duas a quatro semanas {S1, S2}; ninguém mediu o que um diário faz "
              "ao longo de um ano. A lembrança, nesses estudos, é o que as pessoas relatam, já que um sonho "
              "esquecido não pode ser contado diretamente. Quem já se lembra da maior parte dos sonhos não deve "
              "esperar que o diário acrescente mais {S1}. E os estudos sobre incentivo são antigos e chegam até "
              "nós de segunda mão {S3}.",
              "Nada disso torna o diário menos útil. Quer dizer que o seu efeito comprovado é modesto e preciso: "
              "mais sonhos lembrados, sobretudo para quem se lembra de poucos, desde que a pessoa continue "
              "escrevendo depois da primeira semana."],
             []),
        ],
        "faq": [
            ("Qual deve ser o tamanho de uma anotação?",
             "O necessário para registrar o sonho, e não mais. Numa manhã corrida, uma palavra-chave já é uma "
             "anotação válida. O que conta é escrever todos os dias, não escrever bem."),
            ("Devo escrever no meio da noite?",
             "Se você acordar naturalmente de um sonho, uma palavra-chave no escuro basta para trazê-lo de volta "
             "de manhã. Você não precisa acordar de propósito para manter um diário; os despertares noturnos "
             "deliberados fazem parte do treino de sonho lúcido, que custa sono."),
            ("Já me lembro dos meus sonhos na maioria das manhãs. Vale a pena?",
             "O diário não aumentou a lembrança em quem já se lembrava de muitos sonhos {S1}. Ainda assim, pode "
             "valer a pena por outros motivos: encontrar padrões e sinais de sonho, ou se preparar para praticar "
             "o sonho lúcido."),
            ("Minha motivação caiu depois de uma semana. É normal?",
             "Sim, e a pesquisa também viu isso: o efeito tende a diminuir quando a motivação cai depois da "
             "primeira semana {S2}. Diminua a tarefa em vez de parar: uma linha, ou uma palavra, toda manhã."),
            ("O que os meus sonhos significam?",
             "O Onira não interpreta sonhos e não usa dicionários de sonhos. Sonhos não são previsões nem "
             "mensagens. Se um sonho volta sempre, ou se pesadelos atrapalham o seu sono, converse com um médico "
             "ou um especialista em sono."),
        ],
    }

    PT["guides"]["mild"] = {
        "slug": "tecnica-mild-sonho-lucido",
        "nav": "MILD, passo a passo",
        "card": "MILD, a técnica de sonho lúcido mais estudada: os quatro passos, quando fazê-los e as "
                "evidências.",
        "title": "Técnica MILD para sonho lúcido, passo a passo | Onira",
        "desc": "MILD, a técnica de sonho lúcido mais estudada: os quatro passos, quando praticá-los, os erros "
                "comuns e o que os estudos encontraram. Com fontes.",
        "h1": "MILD, passo a passo: a técnica de sonho lúcido mais estudada",
        "lede": "MILD significa Mnemonic Induction of Lucid Dreams, indução mnemônica de sonhos lúcidos: você "
                "treina a sua memória para perceber, da próxima vez, que está sonhando. É a técnica com mais "
                "respaldo na pesquisa recente, e é mais simples do que o nome.",
        "answer": "Durante um breve despertar no meio da noite, geralmente depois de cerca de cinco horas de "
                  "sono: relembre o sonho de onde acabou de sair, repita uma intenção como “da próxima vez que eu "
                  "estiver sonhando, vou lembrar que estou sonhando”, imagine-se de volta nesse sonho percebendo "
                  "que é um sonho, e pegue no sono mantendo a intenção. A MILD se saiu melhor numa revisão dos "
                  "estudos da última década {S6}, mas é um treino, nunca uma garantia: nenhuma técnica funciona "
                  "de forma confiável para todo mundo {S5}.",
        "level": "advanced",
        "parent": "what_is_lucid",
        "safety_box": True,
        "sources": sources("S5", "S6", "S7", "S9", "S11"),
        "cta": cta,
        "sections": [
            ("O que é a MILD",
             ["“Mnemônico” quer dizer “ligado à memória”. A MILD trabalha com o tipo de memória que você usa para "
              "lembrar de fazer algo mais tarde, como pôr uma carta no correio na volta para casa: você ensaia o "
              "momento que quer perceber, para que ele volte à sua mente quando acontecer. Aqui, o momento é o "
              "próximo sonho, e o que você quer perceber é que se trata de um sonho.",
              "Ela é feita durante um despertar noturno, normalmente depois de cerca de cinco horas de sono {S7}. "
              "Esse momento, chamado de [acordar e voltar a dormir](/pt/guias/tecnica-wbtb-acordar-e-voltar-a-dormir/), "
              "é onde a pesquisa obteve os melhores resultados."],
             []),
            ("Método",
             ["Os quatro passos, como foram praticados nos estudos {S7}, com o que cada um pede de você:"],
             ["Relembre em detalhe o sonho de onde acabou de acordar. Fique imóvel, de olhos fechados, e "
              "percorra-o de novo: lugares, pessoas, o que aconteceu, como você se sentiu. Se nada voltar, use um "
              "sonho recente do seu [diário](/pt/guias/diario-de-sonhos-metodo/).",
              "Repita a intenção: “Da próxima vez que eu estiver sonhando, vou lembrar que estou sonhando.” Diga "
              "em silêncio, devagar, e com convicção a cada vez; suas próprias palavras servem, desde que o "
              "sentido continue o mesmo.",
              "Imagine-se de volta nesse sonho, percebendo algo estranho e entendendo que é um sonho. Escolha o "
              "detalhe que não fazia sentido (um lugar, uma pessoa, um texto que mudou) e veja-se parando nele e "
              "pensando: isto é um sonho. Depois imagine, com calma, o que você faria: olhar ao redor, deixar o "
              "sonho continuar.",
              "Pegue no sono mantendo a intenção. Não force nem fique recitando; deixe a intenção ser a última "
              "coisa na sua mente enquanto o sono chega."]),
            ("Quando, e por quanto tempo",
             ["No fim da noite, os períodos de sono em que se sonha (REM) ficam mais longos, e um breve despertar "
              "deixa a mente mais alerta ao voltar para eles {S7, S9}. É por isso que a MILD costuma ser "
              "praticada depois de cerca de cinco horas de sono, durante um breve despertar, e não na hora de "
              "deitar.",
              "Mantenha esse despertar curto. No maior estudo, pegar no sono rapidamente depois da técnica foi um "
              "dos fatores que previam o sucesso: os participantes que terminaram a MILD e adormeceram em até "
              "cinco minutos relataram um sonho lúcido em 45,8% dessas noites {S7}. É um número condicional, "
              "sobre as noites em que as pessoas adormeceram rápido, não uma taxa de sucesso geral.",
              "Os passos em si levam alguns minutos. Como o despertar noturno custa sono, limite a prática a duas "
              "ou três noites por semana, e leia o aviso de segurança abaixo antes de começar."],
             []),
            ("Erros comuns",
             ["Ficar acordado tempo demais. Despertares longos dificultam pegar no sono rápido, e pegar no sono "
              "rápido acompanhou o sucesso {S7}.",
              "Pular o passo de relembrar. Lembrar bem dos sonhos também previa o sucesso {S7}; o primeiro passo "
              "é o que dá material ao ensaio.",
              "Recitar a frase mecanicamente. A intenção funciona como uma decisão, não como uma fórmula; algumas "
              "vezes com atenção valem mais do que muitas vezes sem.",
              "Praticar todas as noites. Isso custa sono, e noites mal dormidas não ajudam ninguém.",
              "Esperar resultados em poucas noites. Os estudos testaram uma semana de prática {S7}, e nenhuma "
              "técnica funciona de forma confiável para todo mundo {S5}. Pense em semanas, e conte como treino "
              "até as noites em que nada acontece."],
             []),
            ("Evidências",
             ["Uma revisão sistemática de 2012 reuniu 35 estudos sobre indução de sonhos lúcidos. A maioria tinha "
              "baixa qualidade metodológica, e nenhuma técnica induzia sonhos lúcidos de forma confiável e "
              "constante; algumas eram promissoras {S5}.",
              "Um estudo australiano com 169 pessoas constatou que testes de realidade, acordar e voltar a dormir "
              "e MILD, juntos, aumentavam os sonhos lúcidos, e que os testes de realidade sozinhos eram os menos "
              "eficazes {S9}.",
              "O International Lucid Dream Induction Study (ILDIS, 355 participantes) acompanhou uma semana de "
              "referência e depois uma semana de prática. MILD e SSILD foram igualmente eficazes, e um híbrido "
              "das duas não acrescentou nada. No grupo que combinava testes de realidade, acordar e voltar a "
              "dormir e MILD, houve relatos de sonhos lúcidos em 17,4% das noites da semana de prática, contra "
              "9,4% na semana de referência. Pegar no sono rapidamente depois da técnica e lembrar bem dos sonhos "
              "previam o sucesso {S7}.",
              "Uma revisão sistemática de 2023, com 19 estudos mais recentes sobre 14 técnicas, considerou a MILD "
              "a mais eficaz {S6}."],
             []),
            ("Limites",
             ["Os estudos mais sólidos testaram uma única semana de prática {S7}, então ninguém pode dizer como os "
              "resultados mudam ao longo de meses. Os sonhos lúcidos foram relatados pelos participantes, não "
              "verificados em laboratório. No grupo combinado, a MILD foi praticada junto com testes de realidade "
              "e um despertar noturno, então a parte dela no resultado não pode ser separada com exatidão. O "
              "número de 45,8% descreve uma parte das noites, não o que esperar de qualquer noite {S7}. E o "
              "quadro geral continua valendo: nenhuma técnica funciona de forma confiável para todo mundo {S5}."],
             []),
            ("Onde a hipnose entra",
             ["Os passos dois e três são uma intenção e um ensaio mental, que é exatamente o que uma sessão de "
              "hipnose oferece naturalmente, e uma sessão que termina deixando você pegar no sono combina com o "
              "último passo. Isso faz da hipnose uma forma confortável de praticar a MILD.",
              "Ela não torna a MILD mais forte. No único teste rigoroso em laboratório, acrescentar hipnose não "
              "produziu mais sonhos lúcidos do que a mesma sugestão sem ela {S11}. Os detalhes estão em "
              "[hipnose e sonho lúcido](/pt/guias/hipnose-e-sonho-lucido/)."],
             []),
        ],
        "faq": [
            ("Posso fazer a MILD na hora de deitar em vez de acordar à noite?",
             "Pode, mas os estudos com os melhores resultados a praticaram durante um despertar noturno, depois "
             "de cerca de cinco horas de sono {S7, S9}. Na hora de deitar, o próximo período de sonho está mais "
             "distante e é mais curto."),
            ("Preciso usar exatamente a mesma frase?",
             "Não. “Da próxima vez que eu estiver sonhando, vou lembrar que estou sonhando” é a formulação "
             "clássica; qualquer frase curta com as suas palavras e o mesmo sentido serve. Mantenha a mesma de "
             "uma noite para a outra."),
            ("Quanto tempo até a MILD funcionar?",
             "Ninguém pode dar um prazo confiável. O maior estudo testou uma semana de prática {S7}, e nenhuma "
             "técnica funciona de forma confiável para todo mundo {S5}. Trate isso como uma habilidade que você "
             "treina ao longo de semanas."),
            ("MILD ou SSILD?",
             "No maior estudo, elas foram igualmente eficazes, e combiná-las não acrescentou nada {S7}. Escolha a "
             "que combina com você: a MILD se você gosta de uma intenção clara, a "
             "[SSILD](/pt/guias/tecnica-ssild/) se prefere simplesmente seguir os seus sentidos."),
            ("Também preciso fazer testes de realidade?",
             "Sozinhos, eles foram a técnica menos eficaz {S9}. Eles faziam parte da prática combinada nos "
             "estudos, então podem ajudar junto com a MILD, mas não são o essencial. Veja "
             "[testes de realidade funcionam?](/pt/guias/testes-de-realidade-funcionam/)"),
        ],
    }

    PT["guides"]["wbtb"] = {
        "slug": "tecnica-wbtb-acordar-e-voltar-a-dormir",
        "nav": "Acordar e voltar a dormir (WBTB)",
        "card": "Acordar e voltar a dormir: a que horas tocar o alarme, quanto tempo ficar acordado, o que "
                "fazer e o que custa.",
        "title": "Acordar e voltar a dormir (WBTB): horário e custo | Onira",
        "desc": "Acordar e voltar a dormir (WBTB) para sonhos lúcidos: quando acordar, quanto tempo ficar "
                "acordado, o que fazer e o custo para o seu sono. Com fontes.",
        "h1": "Acordar e voltar a dormir (WBTB): horário, método e custo",
        "lede": "Acordar e voltar a dormir (WBTB, “wake back to bed”) é menos uma técnica do que um momento: um "
                "breve despertar no fim da noite, em que se pratica a MILD ou a SSILD. Faz parte do que produziu "
                "os melhores resultados na pesquisa, e é também o que custa sono.",
        "answer": "Programe um alarme suave para cerca de cinco horas depois de adormecer, fique acordado só por "
                  "pouco tempo, pratique a MILD ou a SSILD e volte a dormir rápido: no maior estudo, pegar no "
                  "sono rapidamente depois da técnica previa o sucesso {S7}. Isso fragmenta o seu sono por "
                  "definição {S16}, então limite a duas ou três noites por semana, e não faça durante uma fase "
                  "de insônia nem antes de um dia em que precise dirigir cedo ou estar totalmente alerta.",
        "level": "advanced",
        "parent": "what_is_lucid",
        "safety_box": True,
        "sources": sources("S7", "S9", "S16", "S17"),
        "cta": cta,
        "sections": [
            ("Por que acordar à noite",
             ["O sono vem em ciclos, e os períodos de sono em que se sonha (REM) ficam mais longos no fim da "
              "noite. Um breve despertar nesse momento deixa a mente mais alerta ao voltar para o sono com "
              "sonhos {S7, S9}. Acordar e voltar a dormir aproveita as duas coisas: você acorda quando os sonhos "
              "longos estão perto e volta para eles com a mente mais desperta.",
              "Raramente é usado sozinho. É o momento em que se praticam as técnicas com mais evidências, a "
              "[MILD](/pt/guias/tecnica-mild-sonho-lucido/) e a [SSILD](/pt/guias/tecnica-ssild/) {S7, S9}."],
             []),
            ("Método",
             [],
             ["Escolha a noite. Não antes de um dia em que precise dirigir cedo ou estar totalmente alerta, não se "
              "você trabalha à noite, não durante uma fase de insônia, e no máximo duas ou três noites por "
              "semana.",
              "Programe um alarme para cerca de cinco horas depois de adormecer, não para um horário fixo. Escolha "
              "um som suave, em volume baixo, num lugar onde você possa desligá-lo sem se levantar.",
              "Ao acordar, relembre o sonho em que você estava e anote algumas palavras no seu "
              "[diário](/pt/guias/diario-de-sonhos-metodo/), com pouca luz.",
              "Fique acordado só por pouco tempo. Mantenha a luz baixa e fique longe de mensagens e notícias; o "
              "objetivo é uma mente clara, não começar o dia.",
              "Deite-se e pratique a MILD ou a SSILD, alguns minutos no máximo.",
              "Deixe o sono vir. Se ele não vier, abandone a prática nessa noite e simplesmente descanse; uma "
              "noite de sono perdida é um resultado pior do que nenhum sonho lúcido."]),
            ("Quanto tempo ficar acordado",
             ["Pouco. Os estudos em que nos baseamos descrevem o horário do despertar, cerca de cinco horas depois "
              "do início da noite, e constataram que pegar no sono rapidamente depois da técnica acompanhava o "
              "sucesso: no maior estudo, os participantes que terminaram a MILD e adormeceram em até cinco "
              "minutos relataram um sonho lúcido em 45,8% dessas noites {S7}. Esse número é condicional, vale só "
              "para essas noites, não é uma taxa de sucesso geral.",
              "Não encontramos nenhuma evidência de que ficar muito tempo acordado ajude, e um despertar longo "
              "custa mais sono e dificulta voltar a dormir."],
             []),
            ("O que custa",
             ["Acordar e voltar a dormir interrompe o sono por definição. Pesquisadores do sono argumentaram que a "
              "atenção dada aos benefícios do sonho lúcido deixou de lado os riscos da indução deliberada "
              "frequente, a começar pela perturbação do sono {S16}.",
              "Há um segundo custo, menos óbvio. Num estudo que acompanhou pessoas por dois meses, as tentativas "
              "deliberadas de induzir sonhos lúcidos previram um aumento de sintomas de dissociação e de "
              "esquizotipia, enquanto a frequência dos sonhos lúcidos, em si, não estava ligada a problemas "
              "psicológicos {S17}. São resultados iniciais, mas são um motivo para manter a prática ocasional.",
              "Daí a nossa cautela: no máximo duas ou três noites por semana, nunca durante uma fase de insônia, "
              "nunca antes de dirigir cedo ou de um dia em que precise estar totalmente alerta. O quadro completo "
              "está em [riscos do sonho lúcido](/pt/guias/riscos-do-sonho-lucido-estudos/)."],
             []),
            ("Evidências",
             ["Um estudo australiano com 169 pessoas constatou que testes de realidade, acordar e voltar a dormir "
              "e MILD, juntos, aumentavam os sonhos lúcidos; os testes de realidade sozinhos eram os menos "
              "eficazes {S9}.",
              "No International Lucid Dream Induction Study (355 participantes, uma semana de referência e depois "
              "uma semana de prática), o grupo que combinava testes de realidade, acordar e voltar a dormir e MILD "
              "relatou sonhos lúcidos em 17,4% das noites da semana de prática, contra 9,4% na semana de "
              "referência {S7}."],
             []),
            ("Limites",
             ["Nesses estudos, acordar e voltar a dormir está sempre combinado com outra técnica, então o seu "
              "efeito próprio não pode ser separado {S7, S9}. A prática durou uma semana {S7}. Os sonhos lúcidos "
              "foram relatados pelos próprios participantes. E “cerca de cinco horas” é um número típico, não "
              "ajustado às suas noites: se você costuma acordar de um sonho em outro horário, talvez esse seja o "
              "seu momento."],
             []),
        ],
        "faq": [
            ("A que horas devo programar o alarme?",
             "Conte cerca de cinco horas a partir do momento em que você adormece, não a partir de um horário "
             "fixo. Se você adormece às 23h, isso dá por volta das 4h."),
            ("Posso fazer isso todas as noites?",
             "Não recomendamos. Isso fragmenta o sono por definição {S16}; limite a duas ou três noites por "
             "semana, e pare se o seu sono ou os seus dias piorarem."),
            ("E se eu não conseguir voltar a dormir?",
             "Pare a prática nessa noite e descanse. Se isso acontecer com frequência, acordar e voltar a dormir "
             "não é para você neste momento, e se você estiver lidando com insônia, deixe de lado por completo."),
            ("Preciso acordar à noite para ter sonhos lúcidos?",
             "Não. Algumas pessoas têm sonhos lúcidos sem nenhuma prática. Mas os melhores resultados da pesquisa "
             "vieram de técnicas praticadas durante um despertar noturno {S7, S9}."),
            ("Posso usar o celular enquanto estou acordado?",
             "Só para desligar o alarme ou anotar o seu sonho. Mensagens e notícias puxam a mente para o dia, o "
             "contrário do que você quer antes de voltar a dormir."),
        ],
    }

    PT["guides"]["ssild"] = {
        "slug": "tecnica-ssild",
        "nav": "SSILD: a técnica dos sentidos",
        "card": "SSILD, a técnica dos sentidos: os passos, por que ela combina com um áudio guiado e o que dizem "
                "as evidências.",
        "title": "Técnica SSILD: passos e evidências | Onira",
        "desc": "SSILD, a técnica de sonho lúcido iniciado pelos sentidos: os passos (visão, audição, tato), "
                "quando praticar e como se comparou à MILD nos estudos.",
        "h1": "SSILD: a técnica dos sentidos para o sonho lúcido",
        "lede": "A SSILD (Senses Initiated Lucid Dream, sonho lúcido iniciado pelos sentidos) não pede nenhuma "
                "frase para repetir nem cena para imaginar: só a atenção passando devagar pelos seus sentidos, "
                "depois de um despertar noturno. No maior estudo feito até agora, ela se saiu tão bem quanto a "
                "MILD.",
        "answer": "Depois de um breve despertar no meio da noite, deite-se confortavelmente e passe a atenção pela "
                  "visão (o escuro atrás das pálpebras fechadas), pela audição (os sons ao seu redor) e pelo tato "
                  "(as sensações do corpo): alguns ciclos rápidos, depois vários lentos, e então pare e deixe o "
                  "sono vir. No maior estudo, a SSILD foi mais ou menos tão eficaz quanto a MILD {S7}; uma revisão "
                  "posterior a considera uma candidata promissora que ainda precisa ser replicada {S6}. É um "
                  "treino, nunca uma garantia.",
        "level": "advanced",
        "parent": "what_is_lucid",
        "safety_box": True,
        "sources": sources("S7", "S6", "S5"),
        "cta": cta,
        "sections": [
            ("O que é a SSILD",
             ["A SSILD não saiu de um laboratório. Ela se espalhou entre praticantes na internet, e pesquisadores "
              "a testaram depois, ao lado da MILD, no International Lucid Dream Induction Study {S7}.",
              "Enquanto a MILD trabalha com uma intenção e uma cena imaginada, a SSILD trabalha só com a atenção. "
              "Você não tenta ver, ouvir ou sentir nada de especial; só percebe o que já está ali, um sentido "
              "depois do outro, e depois se solta. Não há frase para lembrar, nenhuma respiração para controlar, "
              "nada para acertar."],
             []),
            ("Método",
             ["Pratique durante um [despertar noturno](/pt/guias/tecnica-wbtb-acordar-e-voltar-a-dormir/), depois "
              "de cerca de cinco horas de sono, como nos estudos {S7}."],
             ["Acomode-se na posição em que você costuma dormir, de olhos fechados.",
              "Visão: leve a atenção ao escuro atrás das pálpebras. Não procure imagens; só perceba o que está "
              "ali, mesmo que seja apenas escuro.",
              "Audição: passe a atenção para os sons, no quarto, lá fora, no seu próprio corpo. Só perceba, sem "
              "nomear nem julgar.",
              "Tato: passe a atenção para o corpo, o peso dele no colchão, o cobertor, o calor, um formigamento, "
              "qualquer sensação.",
              "Faça primeiro alguns ciclos rápidos: alguns segundos em cada sentido, e depois o próximo.",
              "Depois vários ciclos lentos: fique mais tempo em cada sentido, sem pressa.",
              "Solte. Pare os ciclos e pegue no sono como de costume, sem tentar segurar nada."]),
            ("O que você pode perceber",
             ["Enquanto o sono chega, você pode ver imagens ou sentir sensações de adormecer: as imagens "
              "hipnagógicas que a maioria das pessoas conhece da beira do sono. Elas são normais. Deixe-as estar, "
              "sem correr atrás delas.",
              "Não se preocupe em contar os ciclos com exatidão nem em fazê-los perfeitamente. Se você adormecer "
              "no meio de um ciclo, tudo bem: pegar no sono rapidamente depois da técnica acompanhou o sucesso no "
              "maior estudo {S7}."],
             []),
            ("Por que ela combina com um áudio guiado",
             ["A SSILD é a técnica mais fácil de seguir com um narrador. A voz marca o ritmo dos ciclos, então "
              "você não tem nada para contar nem lembrar, e ela pode desacelerar à medida que os ciclos "
              "desaceleram e depois ficar em silêncio quando chega a hora de se soltar.",
              "Ela também não precisa de nenhuma instrução de respiração, o que a torna uma boa opção para quem "
              "fica tenso quando presta atenção à respiração."],
             []),
            ("Evidências",
             ["O International Lucid Dream Induction Study teve 355 participantes, uma semana de referência e "
              "depois uma semana de prática. MILD e SSILD foram igualmente eficazes, e um híbrido das duas não "
              "acrescentou nada. Pegar no sono rapidamente depois da técnica e lembrar bem dos sonhos previam o "
              "sucesso {S7}.",
              "Uma revisão sistemática de 2023, com 19 estudos mais recentes sobre 14 técnicas, considerou a MILD "
              "a mais eficaz e citou a SSILD entre as candidatas competitivas que precisam ser replicadas {S6}."],
             []),
            ("Limites",
             ["A maior parte das evidências sobre a SSILD vem de um único estudo grande, com uma semana de prática "
              "e sonhos lúcidos relatados pelos participantes {S7}. A revisão que veio depois pediu replicação "
              "antes de tirar conclusões firmes {S6}. E, como para toda técnica, nenhum método funciona de forma "
              "confiável para todo mundo {S5}."],
             []),
            ("MILD ou SSILD?",
             ["A pesquisa não separa as duas, então escolha pelo seu temperamento. Se você gosta de uma intenção "
              "clara e de uma cena para ensaiar, experimente a [MILD](/pt/guias/tecnica-mild-sonho-lucido/). Se "
              "repetir uma frase parece trabalho, ou se a sua mente divaga quando você imagina, a SSILD pode "
              "combinar mais com você. Combinar as duas na mesma noite não acrescentou nada no estudo {S7}: "
              "escolha uma e mantenha-a por algumas semanas."],
             []),
        ],
        "faq": [
            ("Quantos ciclos devo fazer?",
             "A descrição habitual é alguns ciclos rápidos e depois vários lentos. Não há um número testado; não "
             "conte com precisão, e pare quando sentir o sono chegando."),
            ("E se eu adormecer durante os ciclos?",
             "Tudo bem. Pegar no sono rapidamente depois da técnica acompanhou o sucesso no maior estudo {S7}."),
            ("Posso fazer a SSILD na hora de deitar?",
             "Pode, mas ela foi testada depois de um despertar noturno, cerca de cinco horas depois do início da "
             "noite {S7}, quando os períodos de sonho são mais longos."),
            ("Posso combinar a SSILD com a MILD?",
             "Um híbrido MILD/SSILD não acrescentou nada no maior estudo {S7}. Escolha a que você preferir."),
            ("A SSILD envolve exercícios de respiração?",
             "Não. Ela só passa a atenção pela visão, pela audição e pelo tato, então funciona para quem prefere "
             "deixar a respiração em paz."),
        ],
    }

    PT["guides"]["reality_checks"] = {
        "slug": "testes-de-realidade-funcionam",
        "nav": "Testes de realidade",
        "card": "Testes de realidade: os mais populares, o que os estudos encontraram e quando ainda podem "
                "ajudar.",
        "title": "Testes de realidade funcionam para sonho lúcido? | Onira",
        "desc": "Os testes de realidade são o conselho de sonho lúcido mais popular da internet. O que são, o que "
                "dois grandes estudos encontraram e quando ainda valem a pena.",
        "h1": "Testes de realidade: eles funcionam?",
        "lede": "Ler um texto duas vezes, empurrar um dedo contra a palma da mão, olhar um relógio: os testes de "
                "realidade são a primeira coisa que a maioria das pessoas encontra quando pesquisa sobre sonho "
                "lúcido. A pesquisa dá a eles um lugar modesto.",
        "answer": "Sozinhos, pouca coisa. Em dois dos maiores estudos, os testes de realidade sozinhos foram a "
                  "técnica menos eficaz {S9} e não funcionaram ao longo de uma semana de prática {S7}. Eles ainda "
                  "podem ajudar como parte de uma prática combinada: o grupo que os associou a um despertar "
                  "noturno e à MILD relatou sonhos lúcidos em 17,4% das noites da semana de prática, contra 9,4% "
                  "na semana anterior {S7}. Se você só tem tempo para uma técnica, escolha a MILD.",
        "level": "advanced",
        "parent": "what_is_lucid",
        "safety_box": True,
        "sources": sources("S9", "S7", "S5", "S6"),
        "cta": cta,
        "sections": [
            ("O que são os testes de realidade",
             ["Um teste de realidade é uma verificação rápida, feita várias vezes por dia, de que você não está "
              "sonhando. A ideia é que um hábito praticado com frequência acordado passe para os sonhos: uma "
              "noite, você vai fazer o teste dentro de um sonho, ele vai falhar, e você vai perceber que está "
              "sonhando.",
              "É uma ideia atraente e fácil de explicar, e provavelmente é por isso que é o conselho mais comum na "
              "internet. A questão é se funciona."],
             []),
            ("Os testes mais populares",
             ["Os habituais se apoiam em coisas que costumam se comportar de forma estranha nos sonhos. Ler um "
              "texto, desviar o olhar e ler de novo, para ver se ele mudou. Empurrar um dedo contra a palma da "
              "outra mão, para ver se ele atravessa. Olhar um relógio duas vezes, para ver se a hora faz "
              "sentido.",
              "Nenhum estudo que conhecemos comparou um teste com outro, então não existe um “melhor” teste. "
              "Escolha um ou dois que você consiga fazer com discrição, em qualquer lugar."],
             []),
            ("Método, se você for fazê-los",
             [],
             ["Escolha um ou dois testes e fique com eles; mudar todo dia dispersa a sua atenção.",
              "Associe-os a momentos, e não a um cronômetro: quando algo surpreender você, quando passar por uma "
              "porta, quando pegar o celular.",
              "Faça a pergunta de verdade: “Estou sonhando agora?” Procure ao redor qualquer coisa estranha antes "
              "de responder. Um teste feito mecanicamente dificilmente volta dentro de um sonho.",
              "Anote no seu [diário](/pt/guias/diario-de-sonhos-metodo/) as coisas que se repetem nos seus "
              "sonhos. Fazer um teste quando você encontra uma delas na vida acordada liga o hábito aos seus "
              "próprios sonhos.",
              "Combine-os com uma prática noturna, a MILD depois de um breve despertar, algumas noites por semana. "
              "Foi nesse contexto que eles fizeram parte de um resultado {S7, S9}."]),
            ("Evidências",
             ["Um estudo australiano com 169 pessoas comparou testes de realidade, acordar e voltar a dormir e "
              "MILD. Os três juntos aumentaram os sonhos lúcidos; os testes de realidade sozinhos foram os menos "
              "eficazes {S9}.",
              "O International Lucid Dream Induction Study (355 participantes, uma semana de referência e depois "
              "uma semana de prática) constatou que os testes de realidade não foram eficazes ao longo de uma "
              "semana. No grupo que combinava testes de realidade, acordar e voltar a dormir e MILD, houve relatos "
              "de sonhos lúcidos em 17,4% das noites da semana de prática, contra 9,4% na semana de referência "
              "{S7}.",
              "As revisões apontam na mesma direção: nenhuma técnica induz sonhos lúcidos de forma confiável {S5}, "
              "e entre as técnicas estudadas na última década, a MILD se saiu melhor {S6}."],
             []),
            ("Quando ainda podem ajudar",
             ["Como parte de uma prática combinada. Os testes de realidade estavam no grupo combinado que melhorou "
              "{S7}, embora fizessem pouco sozinhos. Eles não custam nada à noite, levam segundos e treinam o "
              "hábito de perceber coisas estranhas, que é o que a MILD ensaia na imaginação.",
              "Se você gosta deles, mantenha-os como complemento. Se parecem uma obrigação, deixe-os de lado e "
              "coloque o esforço em lembrar dos sonhos e numa técnica noturna."],
             []),
            ("Limites",
             ["As evidências cobrem períodos curtos, uma semana de prática no maior estudo {S7}, então não dá para "
              "descartar um efeito mais lento ao longo de meses. Os sonhos lúcidos foram relatados pelos próprios "
              "participantes. E, dentro do grupo combinado, a parte de cada técnica não pode ser separada com "
              "exatidão {S7, S9}."],
             []),
            ("Um veredito honesto",
             ["Os testes de realidade não são inúteis, mas não são o método que muitas vezes se diz. Sozinhos, "
              "fizeram pouco nos melhores estudos; o lugar deles é ao lado de uma técnica noturna, não no lugar "
              "dela. Se o seu tempo é limitado, use-o para lembrar dos seus sonhos e para a "
              "[MILD](/pt/guias/tecnica-mild-sonho-lucido/)."],
             []),
        ],
        "faq": [
            ("Qual é o melhor teste de realidade?",
             "Nenhum estudo que conhecemos os compara. Escolha um que você consiga fazer em qualquer lugar, e "
             "faça-o com atenção de verdade."),
            ("Quantos testes de realidade por dia?",
             "Não há um número testado. Alguns testes atentos, ligados a momentos do seu dia, são mais úteis do "
             "que dezenas feitos no piloto automático."),
            ("Os testes de realidade funcionam sozinhos?",
             "Não nos melhores estudos: os menos eficazes num {S9}, sem efeito ao longo de uma semana no outro "
             "{S7}."),
            ("Os testes de realidade podem fazer mal?",
             "Eles não custam sono. Mas se verificar faz você duvidar do que é real quando está acordado, ou deixa "
             "você ansioso, pare, e converse com um profissional se a sensação continuar."),
            ("Então por que são recomendados em todo lugar?",
             "Eles são fáceis de explicar e não exigem despertar noturno. A pesquisa só os sustenta como parte de "
             "uma prática combinada {S7}."),
        ],
    }

    PT["guides"]["hypnosis_lucid"] = {
        "slug": "hipnose-e-sonho-lucido",
        "nav": "Hipnose e sonho lúcido",
        "card": "Hipnose e sonho lúcido: o que os estudos mostram, o que não mostram e o que o Onira afirma.",
        "title": "Hipnose e sonho lúcido: o que diz a pesquisa | Onira",
        "desc": "A hipnose pode provocar sonhos lúcidos? O que um estudo de 1984 e uma replicação rigorosa de "
                "2023 encontraram, o que não mostram e o que o Onira afirma.",
        "h1": "Hipnose e sonho lúcido: o que a pesquisa mostra",
        "lede": "O Onira é um aplicativo de hipnose, então esta página importa para nós mais do que a maioria. "
                "Ela diz com clareza o que a pesquisa encontrou sobre hipnose e sonho lúcido, inclusive o "
                "resultado que não favorece a hipnose.",
        "answer": "Não foi demonstrado que a hipnose traga mais sonhos lúcidos do que a mesma técnica sem ela. Um "
                  "pequeno estudo de 1984 relatou resultados impressionantes com sugestão pós-hipnótica {S10}, mas "
                  "uma replicação mais rigorosa em laboratório, em 2023, constatou que um sinal sonoro durante o "
                  "sono ajudou, enquanto a hipnose não acrescentou nada: 3%, 6% e 6% dos relatos de sonho foram "
                  "lúcidos nas condições controle, sinal sonoro e hipnose {S11}. O que a hipnose pode oferecer é "
                  "uma forma confortável de relaxar, definir a intenção e ensaiá-la.",
        "level": "advanced",
        "parent": "what_is_lucid",
        "safety_box": True,
        "sources": sources("S10", "S11", "S5", "S4", "S6", "S7"),
        "cta": cta,
        "sections": [
            ("A ideia: uma sugestão que age depois",
             ["Uma sugestão pós-hipnótica é uma sugestão dada durante a hipnose que deve fazer efeito depois. "
              "Aplicada ao sonho lúcido, seria algo como: “esta noite, quando algo estranho acontecer num sonho, "
              "você vai perceber que está sonhando.”",
              "A ideia é antiga e atraente, e uma revisão sistemática de 2012 incluiu a sugestão pós-hipnótica "
              "entre os métodos promissores, mas não confirmados {S5}. Dois estudos a testaram diretamente."],
             []),
            ("O estudo de 1984",
             ["A tese de J. R. Dane na Universidade da Virgínia, cujo resumo foi publicado na Lucidity Letter, "
              "comparou dois grupos de 15 pessoas: um recebeu instruções para o sonho lúcido acordado, o outro as "
              "mesmas instruções mais uma sugestão pós-hipnótica. Ela relatou resultados impressionantes para o "
              "grupo da hipnose {S10}.",
              "Esse resultado é citado com frequência, mas não pode ter muito peso: dois grupos pequenos, uma tese "
              "em vez de um artigo revisado por pares, e apenas um resumo disponível."],
             []),
            ("A replicação de 2023",
             ["Peters, Erlacher, Müller e Schredl conduziram um estudo de laboratório mais rigoroso, publicado na "
              "Somnologie. Durante o sono, os participantes ouviam um sinal sonoro dizendo “você está sonhando” "
              "ou um sinal neutro (o próprio nome), com ou sem reforço hipnótico antes {S11}.",
              "O sinal sonoro deu mais sonhos lúcidos do que o neutro. O reforço hipnótico não acrescentou nada. "
              "Com critérios rigorosos, a lucidez apareceu em 3% dos relatos de sonho na condição controle, 6% "
              "com o sinal sonoro e 6% com a hipnose {S11}.",
              "Em outras palavras, o que importou foi um sinal que chegava a quem sonhava durante o sono, não a "
              "hipnose. E mesmo com esse sinal, os sonhos lúcidos continuaram raros com critérios rigorosos."],
             []),
            ("O que os estudos mostram, e o que não mostram",
             ["Eles mostram que, no teste mais rigoroso até agora, a hipnose não acrescentou sonhos lúcidos à "
              "mesma sugestão sem ela {S11}. É esse o resultado que o texto do Onira segue.",
              "Eles não mostram que a hipnose seja inútil para tudo o que envolve o sonho lúcido. Ninguém mediu se "
              "uma sessão de hipnose torna a MILD mais fácil de praticar, mais agradável ou mais fácil de manter "
              "por semanas. E um único estudo de laboratório também não é a palavra final. Mas, até que venham "
              "evidências melhores, a posição honesta é que a hipnose é uma forma de fazer uma técnica, não uma "
              "forma de melhorar os seus resultados."],
             []),
            ("Hipnose e lembrança dos sonhos",
             ["A hipnose também já foi usada para lembrar dos sonhos. Deirdre Barrett, psicóloga de Harvard, "
              "descreveu como dava sugestões diretas para lembrar dos sonhos a pessoas que raramente se lembram "
              "deles {S4}. São observações clínicas, não um ensaio controlado, então mostram um uso, não um efeito "
              "comprovado."],
             []),
            ("Como a hipnose se encaixa nas técnicas que funcionam",
             ["A técnica mais estudada, a MILD, se saiu como a mais eficaz numa revisão dos estudos da última "
              "década {S6}. O núcleo dela é uma intenção e um ensaio mental: imaginar-se de volta num sonho, "
              "percebendo algo estranho, entendendo que é um sonho. É exatamente o que uma sessão de hipnose "
              "oferece naturalmente. A SSILD, que se saiu tão bem quanto a MILD no maior estudo {S7}, é um ciclo "
              "de atenção pelos sentidos com um ritmo marcado, que um narrador pode conduzir.",
              "E nesse estudo, pegar no sono rapidamente depois da técnica acompanhou o sucesso {S7}. Uma sessão "
              "que termina deixando você pegar no sono, em vez de despertar você, combina com isso."],
             []),
            ("Método: uma prática de MILD guiada por hipnose",
             ["Se você quiser combinar as duas, esta é a forma que recomendamos, durante um breve despertar depois "
              "de cerca de cinco horas de sono, algumas noites por semana:"],
             ["Acomode-se e relaxe: uma indução curta, ou a sua própria rotina de "
              "[auto-hipnose](/pt/guias/como-aprender-auto-hipnose/).",
              "Relembre em detalhe o sonho de onde acabou de acordar.",
              "Defina a intenção: “da próxima vez que eu estiver sonhando, vou lembrar que estou sonhando.”",
              "Ensaie: imagine-se de volta no sonho, percebendo um detalhe estranho e entendendo, com calma, que "
              "é um sonho.",
              "Deixe a sessão se dissolver no sono, sem despertar no final."]),
            ("O que o Onira afirma, e o que não afirma",
             ["O Onira usa a hipnose para aquilo em que ela é boa aqui: relaxar, definir a intenção com clareza, "
              "ensaiá-la e deixar você pegar no sono. Não afirmamos que a hipnose torne os sonhos lúcidos mais "
              "prováveis do que a mesma técnica sem ela, não prometemos um sonho lúcido em nenhuma noite e não "
              "oferecemos substâncias nem suplementos.",
              "Se você ler em outro lugar que a hipnose é um atalho para o sonho lúcido, confira a fonte. O estudo "
              "mais rigoroso que conhecemos diz o contrário {S11}."],
             []),
        ],
        "faq": [
            ("A hipnose pode me dar sonhos lúcidos?",
             "Isso não foi demonstrado. No estudo mais rigoroso, o reforço hipnótico não acrescentou nada ao mesmo "
             "sinal sem ele {S11}. A hipnose pode ajudar você a relaxar, definir a intenção e ensaiá-la."),
            ("O estudo de 1984 está errado?",
             "Não temos como dizer. Ele relatou resultados impressionantes com dois grupos de 15 pessoas {S10}, mas "
             "era uma tese conhecida por um resumo, e a replicação mais rigorosa de 2023 não encontrou efeito da "
             "hipnose {S11}."),
            ("A hipnose é o mesmo estado que um sonho lúcido?",
             "Não. A hipnose é praticada acordado, com a atenção concentrada; um sonho lúcido acontece durante o "
             "sono. A hipnose pode conduzir você em direção ao sono, e é por isso que uma sessão pode terminar "
             "deixando você adormecer."),
            ("A hipnose pode me ajudar a lembrar dos sonhos?",
             "Sugestões hipnóticas para lembrar dos sonhos já foram usadas na prática clínica, inclusive com "
             "pessoas que raramente se lembram deles {S4}. Isso é experiência clínica, não um ensaio."),
            ("Por que o Onira usa a hipnose para os sonhos mesmo assim?",
             "Porque as técnicas com mais evidências pedem relaxamento, uma intenção e um ensaio mental {S6, S7}, "
             "e uma sessão guiada é uma forma confortável de fazer as três coisas. Dizemos o que ela faz, e nada "
             "além disso."),
        ],
    }

    PT["guides"]["tlr"] = {
        "slug": "sons-e-sonho-lucido-tlr",
        "nav": "Sinais sonoros durante o sono (TLR)",
        "card": "Sinais sonoros durante o sono (TLR): como funciona, os estudos em laboratório e em casa, e o "
                "que um celular pode fazer.",
        "title": "Sinais sonoros para o sonho lúcido (TLR) | Onira",
        "desc": "Reativação direcionada da lucidez (TLR): um som aprendido antes de dormir e tocado de novo no "
                "sono REM. Estudos, limites e o que um celular pode fazer.",
        "h1": "Sinais sonoros durante o sono (TLR): o método mais recente",
        "lede": "A abordagem mais recente do sonho lúcido não depende só do que você faz antes de dormir: ela "
                "envia um lembrete para dentro do próprio sonho. Os primeiros resultados são promissores, e o "
                "método ainda é experimental.",
        "answer": "A reativação direcionada da lucidez (TLR, “targeted lucidity reactivation”) associa um som, às "
                  "vezes com uma luz, a um breve exercício de estado mental lúcido antes de dormir, e depois o "
                  "toca baixinho durante o sono em que se sonha, para que você o reconheça dentro do sonho. Num "
                  "cochilo em laboratório, 50% dos participantes que receberam os sinais tiveram um sonho lúcido "
                  "verificado, contra 17% sem sinais {S12}; com um aplicativo de celular em casa, os sonhos "
                  "lúcidos passaram de 0,74 para 2,11 por semana em média {S15}. Promissor, ainda experimental.",
        "level": "advanced",
        "parent": "what_is_lucid",
        "safety_box": True,
        "sources": sources("S12", "S15", "S11"),
        "cta": cta,
        "sections": [
            ("Como funciona",
             ["Antes de dormir, você faz um exercício para entrar num estado mental lúcido, enquanto toca um som "
              "específico (e, em alguns estudos, uma luz). O sinal fica associado a esse estado mental. Mais "
              "tarde, durante o sono em que se sonha (REM), o mesmo sinal é tocado baixinho. O objetivo é que "
              "quem sonha o reconheça dentro do sonho e se lembre de perguntar se aquilo é um sonho {S12, S15}.",
              "O nome diz isso: o sinal reativa, num momento escolhido, o que foi treinado antes de dormir."],
             []),
            ("Método, como os estudos o aplicaram",
             ["Era assim que funcionavam os protocolos de pesquisa. É uma descrição, não instruções para uso em "
              "casa."],
             ["Antes de dormir: uma sessão de treino em que o sinal toca enquanto o participante pratica o "
              "exercício de estado mental lúcido {S12, S15}.",
              "Durante o sono: o sinal é tocado de novo, baixinho. No laboratório, o sono era monitorado para que o "
              "sinal pudesse tocar durante o sono em que se sonha {S12}; em casa, um aplicativo de celular o "
              "tocava sem saber a fase do sono {S15}.",
              "No sonho: quem sonha pode reconhecer o sinal e perceber que aquilo é um sonho.",
              "No laboratório, um sonho lúcido era confirmado por um sinal que a pessoa adormecida fazia de dentro "
              "do sonho {S12}."]),
            ("O estudo em laboratório",
             ["Carr, Konkoly, Mallett e colegas testaram a TLR durante um cochilo matinal em laboratório. Entre os "
              "participantes que receberam os sinais durante o sono, 50% tiveram um sonho lúcido verificado por "
              "sinal, contra 17% dos que não receberam nenhum sinal durante o sono. A amostra era pequena {S12}."],
             []),
            ("O estudo em casa",
             ["Konkoly, Whitmore, Mallett, Mazurek e Paller levaram o método para casa, com um aplicativo de "
              "celular e sem monitoramento das fases do sono. Em média, os sonhos lúcidos passaram de 0,74 para "
              "2,11 por semana. Em noites alternadas, o sinal treinado se saiu melhor do que sinais fictícios ou "
              "do que nenhum sinal: 17% contra 5% dos participantes numa das comparações {S15}."],
             []),
            ("Um resultado relacionado",
             ["Um estudo de laboratório de 2023 encontrou algo parecido: um sinal falado durante o sono, “você "
              "está sonhando”, deu mais sonhos lúcidos do que um sinal neutro, enquanto acrescentar hipnose antes "
              "não ajudou {S11}. Nesse estudo, o sinal durante o sono importou; a hipnose, não."],
             []),
            ("Limites",
             ["A amostra do laboratório era pequena {S12}. Em casa, os próprios autores apontam dois limites: sem "
              "monitorar as fases do sono, o aplicativo não consegue mirar o sono em que se sonha, e os sinais "
              "podem acordar quem dorme {S15}. Os números de casa são médias, e estes são apenas os primeiros "
              "estudos do método."],
             []),
            ("O que um celular pode e não pode fazer",
             ["Um celular pode conduzir o treino antes de dormir e tocar o sinal durante a noite. Isso faz da TLR o "
              "método “tecnológico” mais promissor, e o único que um celular consegue fazer em parte.",
              "O que ele não consegue, sem uma forma de medir as fases do sono, é saber quando você está no sono "
              "em que se sonha. Um sinal tocado na hora errada pode não fazer nada, e um sinal alto demais pode "
              "acordar você {S15}, o que custa sono como qualquer despertar noturno. O Onira não oferece sinais "
              "sonoros hoje."],
             []),
        ],
        "faq": [
            ("Posso experimentar a TLR em casa?",
             "O estudo em casa usou um aplicativo de pesquisa {S15}. Não conhecemos evidências sobre outros "
             "aplicativos, então trate qualquer montagem caseira como um experimento, mantenha o som baixo e pare "
             "se ele acordar você."),
            ("O som vai me acordar?",
             "Pode acordar: os autores do estudo em casa citam o fato de acordar o usuário como um limite {S15}. "
             "Esse é o principal custo de tocar sinais sem saber a fase do sono."),
            ("A TLR é melhor do que a MILD?",
             "Elas não foram comparadas diretamente nos estudos em que nos baseamos. A TLR acrescenta um sinal "
             "durante o sono a um exercício antes de dormir; os resultados até agora são promissores, mas vêm de "
             "estudos pequenos ou iniciais {S12, S15}."),
            ("É a mesma coisa que ouvir hipnose dormindo?",
             "Não. A TLR usa um sinal curto associado a um exercício de treino. Num estudo relacionado, um sinal "
             "durante o sono ajudou e a hipnose não acrescentou nada {S11}."),
            ("É seguro?",
             "Os estudos não relataram os riscos em detalhe. Sinais que acordam você custam sono, então as "
             "precauções para a prática noturna abaixo valem aqui."),
        ],
    }

    PT["guides"]["lucid_risks"] = {
        "slug": "riscos-do-sonho-lucido-estudos",
        "nav": "Riscos do sonho lúcido: os estudos",
        "card": "Os riscos do treino de sonho lúcido, estudo por estudo: sono, dissociação, paralisia do sono, "
                "pesadelos.",
        "title": "Riscos do sonho lúcido: o que dizem os estudos | Onira",
        "desc": "Os estudos sobre os riscos do sonho lúcido: sono fragmentado, dissociação após treino "
                "deliberado, paralisia do sono, pesadelos. O que mostram e como pesá-los.",
        "h1": "Riscos do sonho lúcido: o que dizem os estudos",
        "lede": "A página para iniciantes sobre segurança dá a resposta prática. Esta percorre os estudos por trás "
                "dela, o que cada um encontrou e quanto peso pode ter.",
        "answer": "O principal custo conhecido é o sono: as técnicas baseadas em despertares noturnos o fragmentam "
                  "por definição {S16}. Num estudo que acompanhou pessoas por dois meses, a indução deliberada "
                  "previu mais sintomas de dissociação e de esquizotipia, enquanto a frequência dos sonhos lúcidos "
                  "não tinha relação com psicopatologia {S17}. Paralisia do sono e sonho lúcido tendem a andar "
                  "juntos {S21}. As evidências são iniciais e mistas {S18}: o bastante para ter cautela, não para "
                  "se alarmar.",
        "level": "advanced",
        "parent": "lucid_safe",
        "safety_box": True,
        "sources": sources("S16", "S17", "S18", "S21", "S19", "S13", "S14"),
        "cta": cta,
        "sections": [
            ("Duas perguntas diferentes",
             ["“O sonho lúcido é arriscado?” mistura duas perguntas. Uma é sobre ter sonhos lúcidos, o que cerca "
              "de metade dos adultos já teve pelo menos uma vez {S14}. A outra é sobre treinar deliberadamente "
              "para tê-los, com despertares noturnos, técnicas e semanas de esforço.",
              "A pesquisa até agora separa as duas, e a diferença importa: os custos encontrados dizem respeito ao "
              "treino deliberado, não aos sonhos lúcidos em si {S17}."],
             []),
            ("Sono fragmentado",
             ["As técnicas com mais respaldo são praticadas durante um despertar noturno, que interrompe o sono por "
              "definição. Vallat e Ruby argumentam que o foco nos benefícios do sonho lúcido deixou de lado os "
              "riscos da indução deliberada frequente, a começar pela perturbação do sono {S16}.",
              "É o custo que todo mundo que treina paga, em algum grau. É por isso que recomendamos no máximo duas "
              "ou três noites por semana, e nenhuma durante uma fase de insônia."],
             []),
            ("Dissociação e esquizotipia",
             ["Aviram e Soffer-Dudek estudaram 187 pessoas, 78 das quais foram acompanhadas dois meses depois. As "
              "tentativas deliberadas de induzir sonhos lúcidos previram um aumento da dissociação (sentir-se "
              "desligado de si mesmo ou do ambiente) e da esquizotipia (uma tendência a percepções e crenças "
              "incomuns) ao longo desses dois meses. A frequência dos sonhos lúcidos, em si, não tinha relação com "
              "psicopatologia, e a intensidade dos sonhos lúcidos estava inversamente relacionada a vários "
              "sintomas {S17}.",
              "Num comentário posterior, Soffer-Dudek pergunta se os sonhos lúcidos fazem bem e considera as "
              "evidências mistas {S18}. Lidos juntos: não foi demonstrado que os sonhos lúcidos façam mal, mas "
              "persegui-los deliberadamente pode não ser para todo mundo, principalmente para quem tem tendência à "
              "dissociação."],
             []),
            ("Paralisia do sono",
             ["A paralisia do sono é a mente acordar enquanto o corpo ainda está na imobilidade do sono em que se "
              "sonha, às vezes com imagens vívidas e assustadoras. Numa pesquisa com 1.928 pessoas, Denis e Poerio "
              "constataram que a frequência da paralisia do sono e a do sonho lúcido estavam positivamente "
              "relacionadas, sobretudo nos episódios com sensações vestibulomotoras (sensações de movimento, como "
              "flutuar). As experiências dissociativas previam as duas {S21}.",
              "Uma ligação numa pesquisa não mostra que uma coisa cause a outra. Mas se a paralisia do sono assusta "
              "você, é um bom motivo para não treinar. Ela passa sozinha; concentrar-se num pequeno movimento, um "
              "dedo da mão ou do pé, ou num som do quarto pode ajudar a encerrá-la. Esse conselho é prática comum, "
              "não evidência de ensaios. Episódios frequentes ou assustadores merecem um médico."],
             []),
            ("Pesadelos e terapia com sonho lúcido",
             ["O sonho lúcido é estudado como tratamento para pesadelos. Uma revisão de 2019 encontrou 10 estudos, "
              "a maioria relatos de caso, e considerou as evidências escassas e inconsistentes {S19}.",
              "Então isso continua sendo pesquisa, não um tratamento para tentar sozinho. Pesadelos recorrentes, "
              "principalmente depois de um evento traumático, merecem um médico ou um especialista em sono; o "
              "Onira não oferece sessões para pesadelos."],
             []),
            ("O que os estudos não mostram",
             ["Eles não mostram que os sonhos lúcidos em si façam mal. No estudo de acompanhamento, a frequência "
              "com que as pessoas tinham sonhos lúcidos não tinha relação com psicopatologia, e sonhos lúcidos "
              "mais intensos acompanhavam menos sintomas {S17}. A maioria dos resultados são associações vindas de "
              "pesquisas por questionário, que não podem dizer o que causa o quê {S18, S21}.",
              "Eles também não mostram que o treino seja seguro para todo mundo. O acompanhamento de dois meses "
              "envolveu 78 pessoas {S17}: um sinal de alerta que merece ser levado a sério, não uma medida do "
              "risco."],
             []),
            ("Substâncias",
             ["Algumas substâncias são vendidas ou discutidas como ajuda para o sonho lúcido. Elas são assunto "
              "médico: converse com um médico. O Onira não oferece nada do tipo."],
             []),
            ("Como pesar tudo isso",
             ["Uma forma sensata de levar a pesquisa para a prática:"],
             ["Comece lembrando dos seus sonhos. Não se conhece nenhuma desvantagem, e lembrar bem vem primeiro de "
              "qualquer forma.",
              "Confira as contraindicações no quadro abaixo. Se alguma se aplicar a você, não treine.",
              "Se você treinar, limite os despertares noturnos a duas ou três noites por semana, nunca antes de um "
              "dia em que precise dirigir cedo ou estar totalmente alerta.",
              "Fique atento a três sinais: o seu sono piora, a prática deixa você com ansiedade, ou os sonhos "
              "começam a ficar difíceis de distinguir da vida acordada.",
              "Se um deles aparecer, pare a prática noturna e converse com um profissional. Mantenha o diário se "
              "gostar dele."]),
            ("Benefícios, em poucas palavras",
             ["As pessoas usam os sonhos lúcidos para aproveitar o sonho, ensaiar um movimento ou explorar uma "
              "ideia {S13}. A pesquisa sobre esses usos ainda está no começo, então eles são motivos pelos quais "
              "as pessoas praticam, não benefícios comprovados para pôr na balança contra os custos."],
             []),
        ],
        "faq": [
            ("O sonho lúcido pode fazer perder o contato com a realidade?",
             "A pesquisa não mostra que os sonhos lúcidos façam isso. Ela associa, sim, o treino deliberado a mais "
             "dissociação em algumas pessoas {S17}. Se os sonhos começarem a ficar difíceis de distinguir da vida "
             "acordada, pare e converse com um profissional."),
            ("O sonho lúcido faz mal para o sono?",
             "Não se sabe de nenhum mal que os sonhos lúcidos em si façam ao sono. Já o treino que faz você acordar "
             "à noite custa sono {S16}, e é por isso que sugerimos no máximo duas ou três noites por semana."),
            ("A paralisia do sono é perigosa?",
             "Ela assusta, mas não se sabe que seja perigosa, e passa sozinha. Ela está ligada ao sonho lúcido "
             "{S21}. Se os episódios forem frequentes ou assustarem você, converse com um médico, e não treine o "
             "sonho lúcido."),
            ("O sonho lúcido pode curar pesadelos?",
             "Isso está sendo estudado, mas as evidências são escassas e inconsistentes {S19}. Procure um médico "
             "ou um especialista em sono para pesadelos recorrentes."),
            ("E a galantamina ou os suplementos?",
             "São assunto médico. Converse com um médico; o Onira não oferece nada do tipo."),
        ],
    }
