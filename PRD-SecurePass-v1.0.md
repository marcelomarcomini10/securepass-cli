# PRD — SecurePass CLI v1.0

## 1. Visão Geral do Produto

O **SecurePass CLI** é uma aplicação de linha de comando desenvolvida em Python para geração de senhas seguras, aleatórias e configuráveis.

O projeto foi desenvolvido como mini-projeto do curso de Especialização em Engenharia de Software com uso de Inteligência Artificial Generativa, com foco em aplicar boas práticas de desenvolvimento, documentação, testes e uso assistido de IA no ciclo de construção de software.

---

## 2. Problema

Usuários frequentemente criam senhas fracas, repetidas ou previsíveis, aumentando riscos de acesso indevido a contas e sistemas.

Além disso, muitas ferramentas simples de geração de senha não deixam claro quais critérios foram utilizados, nem permitem personalização suficiente para diferentes necessidades.

---

## 3. Objetivo do Produto

Criar uma ferramenta simples, funcional e testável que permita ao usuário gerar senhas seguras diretamente pelo terminal, com critérios configuráveis.

O produto deve permitir:

- definir o tamanho da senha;
- definir a quantidade de senhas a serem geradas;
- incluir ou remover letras maiúsculas;
- incluir ou remover letras minúsculas;
- incluir ou remover números;
- incluir ou remover caracteres especiais;
- validar entradas inválidas;
- garantir que a senha respeite os critérios selecionados.

---

## 4. Público-Alvo

O projeto é direcionado a:

- usuários que desejam gerar senhas seguras rapidamente;
- estudantes de programação;
- desenvolvedores iniciantes;
- profissionais que precisam de uma ferramenta simples via terminal;
- avaliadores do curso, interessados na clareza do código, documentação e testes.

---

## 5. Escopo do MVP

A versão inicial do produto contempla uma aplicação CLI em Python.

### Incluído no MVP

- Geração de senha segura via terminal.
- Uso da biblioteca `secrets` para geração criptograficamente segura.
- Configuração do tamanho da senha.
- Configuração da quantidade de senhas.
- Opções para excluir grupos de caracteres.
- Validação de erros.
- Testes automatizados com `pytest`.
- README com instruções de instalação, execução e exemplos.
- Documento PRD com visão, requisitos e critérios de aceitação.

### Fora do Escopo nesta Versão

- Interface web.
- Interface gráfica desktop.
- Armazenamento de senhas.
- Integração com gerenciadores de senha.
- Cópia automática para área de transferência.
- Cálculo formal de entropia.
- Publicação como pacote instalável no PyPI.

---

## 6. Requisitos Funcionais

### RF01 — Gerar senha padrão

O sistema deve gerar uma senha padrão com 16 caracteres quando nenhum parâmetro for informado.

### RF02 — Configurar tamanho da senha

O sistema deve permitir que o usuário informe o tamanho da senha por meio do argumento `--tamanho` ou `-t`.

### RF03 — Configurar quantidade de senhas

O sistema deve permitir que o usuário informe quantas senhas deseja gerar por meio do argumento `--quantidade` ou `-q`.

### RF04 — Excluir letras maiúsculas

O sistema deve permitir excluir letras maiúsculas usando o argumento `--sem-maiusculas`.

### RF05 — Excluir letras minúsculas

O sistema deve permitir excluir letras minúsculas usando o argumento `--sem-minusculas`.

### RF06 — Excluir números

O sistema deve permitir excluir números usando o argumento `--sem-numeros`.

### RF07 — Excluir caracteres especiais

O sistema deve permitir excluir caracteres especiais usando o argumento `--sem-especiais`.

### RF08 — Validar ausência de conjuntos de caracteres

O sistema deve gerar erro quando o usuário remover todos os tipos de caracteres possíveis.

### RF09 — Validar tamanho mínimo

O sistema deve gerar erro quando o tamanho solicitado for menor que a quantidade de conjuntos de caracteres selecionados.

### RF10 — Garantir presença dos tipos selecionados

O sistema deve garantir que a senha gerada contenha ao menos um caractere de cada tipo selecionado.

---

## 7. Requisitos Não Funcionais

### RNF01 — Segurança

A geração das senhas deve utilizar biblioteca adequada para geração segura de valores aleatórios. No projeto, foi utilizada a biblioteca `secrets` do Python.

### RNF02 — Simplicidade

A aplicação deve ser simples de instalar, executar e compreender.

### RNF03 — Testabilidade

As principais funções devem ser testáveis por meio de testes automatizados.

### RNF04 — Portabilidade

O projeto deve poder ser executado em ambientes com Python 3.8 ou superior.

### RNF05 — Manutenibilidade

O código deve ser organizado, comentado e documentado de forma suficiente para facilitar futuras alterações.

### RNF06 — Reprodutibilidade

O README deve conter instruções claras para que outra pessoa consiga instalar, executar e testar o projeto.

---

## 8. Critérios de Aceitação

### CA01 — Geração padrão

**Dado** que o usuário executa o programa sem parâmetros,  
**quando** o comando é executado,  
**então** o sistema deve gerar uma senha com 16 caracteres.

### CA02 — Tamanho personalizado

**Dado** que o usuário informa `--tamanho 24`,  
**quando** o comando é executado,  
**então** o sistema deve gerar uma senha com 24 caracteres.

### CA03 — Múltiplas senhas

**Dado** que o usuário informa `--quantidade 5`,  
**quando** o comando é executado,  
**então** o sistema deve gerar 5 senhas.

### CA04 — Exclusão de caracteres especiais

**Dado** que o usuário informa `--sem-especiais`,  
**quando** a senha é gerada,  
**então** ela não deve conter caracteres especiais.

### CA05 — Senha apenas numérica

**Dado** que o usuário remove letras maiúsculas, minúsculas e caracteres especiais,  
**quando** a senha é gerada,  
**então** ela deve conter apenas números.

### CA06 — Erro sem conjuntos selecionados

**Dado** que o usuário remove todos os tipos de caracteres,  
**quando** o sistema tenta gerar a senha,  
**então** deve ser exibida uma mensagem de erro.

### CA07 — Erro de tamanho insuficiente

**Dado** que o usuário seleciona quatro tipos de caracteres,  
**quando** informa tamanho menor que quatro,  
**então** o sistema deve impedir a geração e exibir erro.

---

## 9. Regras de Negócio

- Pelo menos um tipo de caractere deve estar habilitado.
- O tamanho da senha deve ser compatível com a quantidade de tipos de caracteres selecionados.
- A senha deve conter ao menos um caractere de cada tipo selecionado.
- A geração deve priorizar aleatoriedade segura.
- O sistema não deve armazenar senhas geradas.

---

## 10. Arquitetura Simplificada

O projeto foi estruturado em uma arquitetura simples, composta por:

- função de geração de senha;
- função de geração de múltiplas senhas;
- parser de argumentos da CLI;
- função principal de execução;
- testes automatizados separados em pasta própria.

Estrutura esperada:

```text
securepass-cli/
├── gerador_senhas.py
├── README.md
├── PRD-SecurePass-v1.0.md
├── requirements.txt
├── pytest.ini
├── .gitignore
└── tests/
    └── test_gerador_senhas.py

##11. Uso da Inteligência Artificial Generativa

A IA generativa foi utilizada como apoio no desenvolvimento do projeto, principalmente para:

apoiar a escolha do escopo do mini-projeto;
sugerir a estrutura inicial do repositório;
auxiliar na criação do código Python;
sugerir boas práticas para validação de entradas;
recomendar o uso da biblioteca secrets;
apoiar a criação de testes automatizados;
estruturar o README;
estruturar este PRD;
identificar limitações e próximos passos.

A IA foi utilizada como ferramenta de apoio, mas as sugestões foram revisadas, executadas e validadas durante o desenvolvimento.

## 12. RISCOS E LIMITACOES 

| Risco ou limitação              | Impacto                                                          | Mitigação                                        |
| ------------------------------- | ---------------------------------------------------------------- | ------------------------------------------------ |
| Uso incorreto pelo usuário      | Senhas podem ser mal utilizadas ou armazenadas de forma insegura | Incluir orientação no README                     |
| Falta de interface gráfica      | Usuários não técnicos podem ter dificuldade                      | Evoluir futuramente para interface web           |
| Ausência de cálculo de entropia | A avaliação de força da senha ainda é limitada                   | Implementar cálculo de entropia em versão futura |
| Dependência de terminal         | Pode limitar usabilidade                                         | Criar alternativa web no futuro                  |


## 13. Testes Planejados

Os testes devem verificar:

geração com tamanho padrão;
geração com tamanho personalizado;
presença dos tipos de caracteres selecionados;
ausência de tipos excluídos;
geração de múltiplas senhas;
erro quando nenhum tipo de caractere é selecionado;
erro quando tamanho é insuficiente;
geração apenas com números.



14. Roadmap Futuro

Possíveis evoluções:

interface web em HTML, CSS e JavaScript;
cálculo de entropia;
geração de senhas memoráveis;
cópia automática para área de transferência;
criação de pacote instalável;
publicação de release no GitHub;
melhoria visual da documentação;
criação de exemplos adicionais de uso.

##15. Conclusão

O SecurePass CLI foi proposto como um mini-projeto de escopo controlado, adequado para demonstrar a aplicação de IA generativa no ciclo de desenvolvimento de software.

O projeto atende ao objetivo de criar uma aplicação funcional, documentada, testável e organizada, mantendo simplicidade suficiente para execução dentro do contexto do laboratório introdutório do curso.