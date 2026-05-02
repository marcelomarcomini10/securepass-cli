# SecurePass CLI — Gerador de Senhas Seguras

Aplicação de linha de comando desenvolvida em Python para geração de senhas seguras, configuráveis e aleatórias, com base em critérios definidos pelo usuário.

Este projeto foi desenvolvido como mini-projeto do Módulo 4 do curso de Especialização em Engenharia de Software com uso de Inteligência Artificial Generativa.

---

## Sobre o Projeto

O **SecurePass CLI** tem como objetivo oferecer uma ferramenta simples, funcional e testável para geração de senhas seguras via terminal.

O usuário pode definir o tamanho da senha, a quantidade de senhas a serem geradas e os tipos de caracteres que deseja incluir ou excluir, como letras maiúsculas, letras minúsculas, números e caracteres especiais.

O projeto também busca demonstrar boas práticas de desenvolvimento de software, incluindo:

- separação entre lógica principal e interface de linha de comando;
- validação de entradas;
- uso de biblioteca criptograficamente segura;
- testes automatizados;
- documentação clara para instalação, execução e manutenção.

---

## Funcionalidades

- Geração de senhas com tamanho configurável.
- Geração de múltiplas senhas em um único comando.
- Inclusão ou exclusão dos seguintes tipos de caracteres:
  - letras maiúsculas;
  - letras minúsculas;
  - números;
  - caracteres especiais.
- Validação de parâmetros de entrada.
- Garantia de presença mínima dos tipos de caracteres selecionados.
- Testes automatizados com `pytest`.

---

## Tecnologias Utilizadas

- **Python 3.8+**
- **argparse** — criação da interface de linha de comando.
- **secrets** — geração criptograficamente segura de valores aleatórios.
- **string** — conjuntos padrão de caracteres.
- **pytest** — execução dos testes automatizados.

---

## Instalação

### Pré-requisito

É necessário ter o Python 3.8 ou superior instalado.

Para verificar a versão instalada:

```bash
python --version

---------------------------------------------------------------------------------------------------

CLONE O REPOSITORIO

git clone https://github.com/marcelomarcomini10/securepass-cli.git
cd securepass-cli

---------------------------------------------------------------------------------------------------

CRIE O AMBIENTE VIRTUAL

python -m venv .venv
.\.venv\Scripts\Activate.ps1

---------------------------------------------------------------------------------------------------

INSTALE DEPENDENCIAS

pip install -r requirements.txt

---------------------------------------------------------------------------------------------------

COMO USAR

python gerador_senhas.py [opções]

---------------------------------------------------------------------------------------------------

Opções disponíveis
Opção	            Descrição	                            Padrão
-t, --tamanho	    Define o tamanho da senha               16
-q, --quantidade    Define a quantidade de senhas geradas   1
--sem-maiusculas    Remove letras maiúsculas                —
--sem-minusculas    Remove letras minúsculas                —
--sem-numeros       Remove números                          —
--sem-especiais     Remove caracteres especiais             —

---------------------------------------------------------------------------------------------------

EXEMPLOS DE USO

Gerar uma senha padrão
python gerador_senhas.py

Gerar uma senha com 20 caracteres
python gerador_senhas.py --tamanho 20

Gerar 5 senhas com 24 caracteres
python gerador_senhas.py --tamanho 24 --quantidade 5

Gerar senha sem caracteres especiais
python gerador_senhas.py --tamanho 16 --sem-especiais

Gerar senha apenas com números
python gerador_senhas.py --tamanho 10 --sem-maiusculas --sem-minusculas --sem-especiais

---------------------------------------------------------------------------------------------------
TESTES

Os testes automatizados podem ser executados com:

pytest tests/

Os testes cobrem:

geração de senha com tamanho padrão;
geração de senha com tamanho personalizado;
presença de letras maiúsculas, minúsculas, números e caracteres especiais;
exclusão de caracteres especiais;
geração de senha apenas numérica;
validação de erro quando nenhum tipo de caractere é selecionado;
validação de erro quando o tamanho é insuficiente;
geração de múltiplas senhas;
validação de quantidade mínima de senhas.
---------------------------------------------------------------------------------------------------
ESTRUTURA DO PROJETO

securepass-cli/
├── gerador_senhas.py              # Código principal e interface CLI
├── README.md                      # Documentação principal do projeto
├── PRD-SecurePass-v1.0.md          # Documento de requisitos do produto
├── requirements.txt               # Dependências do projeto
├── pytest.ini                     # Configuração do pytest
├── .gitignore                     # Arquivos ignorados pelo Git
└── tests/
    └── test_gerador_senhas.py      # Testes automatizados

---------------------------------------------------------------------------------------------------
Como a IA Generativa Apoiou o Desenvolvimento

A IA generativa foi utilizada como apoio durante diferentes etapas do desenvolvimento do projeto, principalmente para:

estruturar o escopo do mini-projeto;
sugerir a organização inicial dos arquivos;
apoiar a criação da lógica de geração de senhas;
revisar critérios de segurança, como o uso da biblioteca secrets;
sugerir testes automatizados;
apoiar a documentação do README;
auxiliar na identificação de limitações e próximos passos.

Apesar do apoio da IA, o código foi revisado, executado e validado manualmente. Os testes automatizados também foram utilizados para verificar se as principais funcionalidades estavam funcionando conforme esperado.

---------------------------------------------------------------------------------------------------
Limitações Identificadas
O projeto atual funciona apenas via linha de comando.
A ferramenta não armazena histórico de senhas geradas.
Não há interface gráfica ou web nesta versão inicial.
A validação de força da senha é baseada nos critérios selecionados, mas ainda não calcula uma pontuação formal de entropia.
A segurança depende também do uso consciente pelo usuário, como não compartilhar ou armazenar senhas em locais inseguros.

---------------------------------------------------------------------------------------------------
PROXIMOS PASSOS

Possíveis evoluções futuras incluem:

criação de uma interface web simples;
cálculo estimado de entropia da senha;
opção de copiar senha automaticamente para a área de transferência;
geração de senhas memoráveis com palavras;
criação de pacote instalável via pip;
melhoria da documentação técnica do código.


---------------------------------------------------------------------------------------------------
