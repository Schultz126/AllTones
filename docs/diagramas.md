# Diagramas do AllTones

Modelos iniciais da primeira versão, derivados dos [requisitos do sistema](requisitos.md).

## Arquitetura

```mermaid
---
config:
  theme: base
  themeVariables:
    darkMode: false
    background: "#FFFFFF"
    fontFamily: "system-ui, sans-serif"
    fontSize: "16px"
    primaryColor: "#E8F1FF"
    primaryTextColor: "#0F172A"
    primaryBorderColor: "#315B94"
    secondaryColor: "#EFF6FF"
    secondaryTextColor: "#0F172A"
    tertiaryColor: "#F8FAFC"
    tertiaryTextColor: "#0F172A"
    textColor: "#0F172A"
    lineColor: "#475569"
    edgeLabelBackground: "#FFFFFF"
  themeCSS: |
    & { background-color: #FFFFFF; }
    text, tspan { fill: #0F172A; }
    .label, .nodeLabel, .edgeLabel { color: #0F172A; }
---
flowchart TB
    Musico["Músico"] --> App["Aplicativo React Native"]
    Contratante["Contratante"] --> App
    Equipe["Equipe AllTones<br/>Duas contas administrativas"] --> Admin["Acesso administrativo"]

    App --> API
    Admin --> API

    subgraph Backend["Backend Python / FastAPI"]
        API["API autenticada"]
        Contas["Contas e permissões"]
        Bandas["Bandas, vínculos e repertório"]
        Ensaios["Ensaios, conflitos de agenda e sugestões"]
        Vitrine["Vitrine e agenda pública"]
        Gestao["Gestão da plataforma"]

        API --> Contas
        API --> Bandas
        API --> Ensaios
        API --> Vitrine
        API --> Gestao
    end

    Contas --> DB[("PostgreSQL")]
    Bandas --> DB
    Ensaios --> DB
    Vitrine --> DB
    Gestao --> DB

    classDef pessoa fill:#F1F5F9,stroke:#64748B,color:#0F172A
    classDef acesso fill:#E0F2FE,stroke:#0369A1,color:#0F172A
    classDef modulo fill:#E8F1FF,stroke:#315B94,color:#0F172A
    classDef banco fill:#DCFCE7,stroke:#15803D,color:#0F172A
    class Musico,Contratante,Equipe pessoa
    class App,Admin,API acesso
    class Contas,Bandas,Ensaios,Vitrine,Gestao modulo
    class DB banco
    style Backend fill:#F8FAFC,stroke:#64748B,color:#0F172A
    linkStyle default stroke:#475569,stroke-width:1.5px
```

O Expo Go é usado no desenvolvimento do aplicativo. A API controla o acesso à vitrine, às bandas e às operações administrativas. Os blocos dentro do backend representam áreas de responsabilidade da mesma aplicação FastAPI. A equipe ainda pode decidir se a interface administrativa ficará no aplicativo ou em outro cliente.

O contratante faz login para consultar localidade, telefone, estilo musical e agenda pública. O contato pelo telefone da banda e o acerto financeiro ocorrem entre as partes.

## Modelo conceitual de dados

![Modelo conceitual de dados do AllTones. Usuários e bandas se relacionam por vínculos. Bandas têm repertório, ensaios e vitrine com compromissos públicos. Músicas do ensaio associam o repertório à lista ordenada do ensaio.](modelo-conceitual.svg)

- **Conta e vínculo.** Uma conta pode existir sem banda. O vínculo registra o papel de responsável, co-líder ou integrante em cada banda. As duas contas administrativas têm acesso global. A banda nasce com o vínculo do criador. O responsável transfere o papel para outro integrante antes de sair da banda ou excluir a conta.
- **Ensaio e repertório.** Cada ensaio pertence a uma banda. `musicas_ensaio` guarda a lista de músicas do repertório e a ordem de execução. O sistema gera essa lista por sugestão quando ela não é definida manualmente no agendamento.
- **Conflitos.** Ao criar ou remarcar um ensaio, a API cruza o período solicitado com os ensaios em aberto da banda e das outras bandas que tenham um integrante em comum.
- **Sugestões.** A API calcula a última vez que uma música foi tocada a partir dos ensaios concluídos. A sugestão usa essa informação, o estado da música, a quantidade solicitada e o tempo disponível. O modelo representa a lista salva do ensaio. Armazenar sugestões separadamente é uma decisão de implementação.
- **Vitrine.** O responsável cadastra os compromissos da agenda pública. Os contratantes autenticados consultam esses registros na vitrine.
