# Discord App Access

O Discord App Access é um complemento do NVDA que facilita o uso dos dois aplicativos de desktop do Discord com um leitor de tela:

- o **aplicativo novo**, escrito em Rust (o Discord o chama de Phoenix; ele pode ser escolhido em Configurações > Phoenix);
- o **aplicativo mais antigo**, construído sobre o Chromium.

Ele funciona em todos os idiomas do Discord: baseia-se na estrutura dos aplicativos, nunca nos textos deles. As mensagens do próprio complemento e este guia estão disponíveis nos 30 idiomas do Discord.

## Instalação

1. Baixe o arquivo `.nvda-addon` da [versão mais recente](https://github.com/Naxedim/DiscordAppAccess/releases/latest) ou instale o complemento pela Loja de complementos do NVDA.
2. Abra o arquivo e confirme: o NVDA instala o complemento e pede para reiniciar.
3. Se você usava o complemento anterior chamado “Discord Phoenix Access” ou “discordAccess”, remova-o: o Discord App Access faz tudo o que eles faziam.

O complemento precisa do NVDA 2025.1 ou posterior.

## Aplicativo novo (Phoenix)

O aplicativo novo não fornece ao NVDA nenhuma página da web: sem este complemento, não existe modo de navegação algum. O complemento cria um, com base no Discord em um navegador da web, com os mesmos títulos, regiões, listas e funções.

### Lendo a janela

- O modo de navegação funciona como em uma página da web: as setas leem a janela, as teclas de navegação rápida funcionam (H para cada mensagem, D para regiões, B para botões, K para links, E para campos de edição, F para campos de formulário, I para itens de lista), NVDA+F7 lista os elementos, Enter ativa, Shift com as setas seleciona o texto.
- NVDA+F5 lê a janela inteira novamente.
- A página acompanha o Discord: quando você troca de canal e quando chegam novas mensagens, sem que você faça nada.
- Cada mensagem é um item de lista; o cabeçalho dela (autor e hora) é um título de nível 3. Uma mensagem que vem depois de outra da mesma pessoa começa com a hora.
- A caixa de entrada, as configurações, o Soundboard e o compartilhamento de tela são caixas de diálogo, com os títulos da página da web.
- Enter em um servidor ou em uma mensagem direta o abre; Enter em uma categoria de canais a recolhe ou expande.
- Escape fecha a caixa de diálogo em que você está, mesmo quando o Discord deixou o foco em outro lugar. No campo de mensagem, Escape volta ao modo de navegação.

### Mensagens

- Quando você chega às primeiras mensagens de um canal, as mais antigas são carregadas.
- Depois de rolar para cima, um botão “Ir para as mensagens recentes” segue a última mensagem carregada, e Ctrl+End na lista de mensagens faz o mesmo: o Discord volta às mensagens mais recentes e o cursor vai para a última. Em outros lugares, Ctrl+End continua sendo a tecla do NVDA.
- As listas de amigos, mensagens diretas e membros carregam o restante dos itens quando você chega ao final delas.

### Escrita e ortografia

O aplicativo novo não informa ao NVDA quais palavras estão escritas errado. O complemento usa o corretor ortográfico do Windows (o mesmo que o Edge e o Word usam), no idioma do seu NVDA ou no idioma do seu Windows, se o do NVDA não tiver dicionário.

- No campo de mensagem, o NVDA toca o som de erro de ortografia quando você digita uma palavra errada e lê os erros como faz em um navegador.
- NVDA+alt+f lista os erros de ortografia do campo.
- A tecla Aplicativos em uma palavra errada abre um menu: as correções, Ignorar, Adicionar ao dicionário e o menu do próprio Discord.

### Menus e interruptores

- A tecla Aplicativos e Shift+F10 abrem o menu do elemento em que você está (o aplicativo novo abre o menu do elemento sob o mouse).
- Nos menus, as setas não ficam mais presas em caixas de seleção; a seta para a esquerda em um submenu volta à opção que o abriu.
- Microfone e som são interruptores (tecla X). Ctrl+Shift+M e Ctrl+Shift+D, teclas do próprio Discord, dizem o que mudou.
- Os botões de câmera, compartilhamento de tela e atividade dizem o que fazem.

### Voz

- Em um canal de voz, NVDA+alt+p diz a latência média, a última latência e a perda de pacotes. O complemento abre a janela de detalhes de voz, lê e fecha.

### Servidores

- Ctrl+6 abre o 6º item da lista de servidores em teclados nos quais essa tecla dá “-” (AZERTY francês): o aplicativo novo não faz isso sozinho.

## Aplicativo mais antigo

- Os menus de contexto (tecla Aplicativos em uma pessoa, um canal ou uma mensagem) são lidos por inteiro, inclusive as partes que o Discord deixa de fora do nome da opção; uma opção que abre um submenu avisa isso.
- No controle deslizante de volume do usuário, as setas para a esquerda e para a direita mudam o volume, e as setas para cima e para baixo passam para as outras opções do menu.
- Quando o Discord solta o foco na página enquanto um menu ainda está aberto, o foco volta à última opção. NVDA+alt+m faz isso manualmente.
- A lista de servidores muda sozinha para o modo de foco: um servidor por linha.
- Os botões de câmera, compartilhamento de tela e atividade dizem o que fazem.

## Teclas

Todas estas teclas funcionam somente no Discord. Elas podem ser alteradas em Comandos de entrada do NVDA, categoria Discord.

| Tecla | Ação |
| --- | --- |
| NVDA+F5 | Aplicativo novo: ler a janela inteira novamente |
| NVDA+F7 | Aplicativo novo: lista de elementos (títulos, links, botões...) |
| Escape | Aplicativo novo: fechar a caixa de diálogo em que você está; no campo de mensagem, voltar ao modo de navegação |
| Ctrl+End | Aplicativo novo, na lista de mensagens depois de rolar para cima: voltar às mensagens mais recentes |
| Aplicativos, Shift+F10 | Aplicativo novo: menu do elemento em que você está; em uma palavra errada, as correções |
| NVDA+alt+f | Listar os erros de ortografia do campo de mensagem |
| NVDA+alt+p | Aplicativo novo, em um canal de voz: dizer o ping da conexão |
| Ctrl+Shift+M, Ctrl+Shift+D | Aplicativo novo: teclas do próprio Discord para microfone e som; o NVDA diz o que mudou |
| Ctrl+6 | Aplicativo novo, teclados em que essa tecla dá “-”: abrir o 6º item da lista de servidores |
| NVDA+alt+m | Aplicativo mais antigo: voltar à última opção do menu |
| NVDA+alt+r | Escrever um relatório sobre o elemento atual, nos dois aplicativos |

## Atualizações

Uma vez por dia, o complemento procura uma versão mais nova no GitHub e pergunta antes de instalá-la: Instalar agora, Amanhã (também Escape) ou Lembrar em 7 dias. Essa verificação fica desativada quando o complemento foi instalado pela Loja de complementos do NVDA, que cuida das atualizações por conta própria. Uma tecla para a verificação manual pode ser atribuída em Comandos de entrada do NVDA, categoria Discord.

## O que o complemento faz em seu nome

O aplicativo novo não oferece ao NVDA nenhuma forma de fazer algumas coisas. Somente nesses casos o complemento age como um usuário agiria, dentro da janela do Discord:

- **Roda do mouse**: para carregar mensagens mais antigas, para trazer de volta as recentes, para carregar o restante de uma lista e para trazer um item de uma lista à vista antes de seu menu abrir. A roda é uma mensagem enviada à janela do Discord: o ponteiro do mouse não se move.
- **Clique com o botão direito**: a tecla Aplicativos e Shift+F10 abrem o menu do elemento em que você está por meio de um clique com o botão direito no lugar dele.
- **Teclas**: substituir uma palavra errada digita a correção, por meio de mensagens enviadas à janela do Discord, não de pressionamentos reais de tecla. Enter é enviado para abrir um servidor, uma mensagem direta, um botão com menu ou uma janela; Escape é enviado depois que o foco é recolocado em uma caixa de diálogo, para que o Discord a feche.

Sempre que o aplicativo novo oferece uma forma de agir pelo UI Automation, o complemento a usa e não envia nada. No aplicativo mais antigo, o complemento apenas repassa ao Discord as suas próprias teclas.

## Privacidade e rede

A única conexão é a verificação diária de atualizações nas versões deste complemento no GitHub (nenhuma quando ele foi instalado pela Loja de complementos). Nada é coletado nem enviado a lugar algum.

## Relatando um problema

1. Vá ao elemento em que o problema acontece e pressione NVDA+alt+r: o complemento grava um relatório e diz “Relatório do Discord salvo”.
2. Os relatórios ficam na pasta `%APPDATA%\nvda\discordAppAccess-reports`. Eles podem conter nomes de pessoas, servidores e canais: leia-os antes de compartilhar.
3. Abra um problema no [GitHub](https://github.com/Naxedim/DiscordAppAccess/issues) com o relatório e o que você fez.

## Outros complementos

O Discord App Access funciona junto com o complemento Discord Message Hotkeys: o NVDA carrega apenas um módulo para o Discord, então este complemento coloca o seu primeiro e se apoia no outro, cujas teclas continuam funcionando. Nenhum outro aplicativo e nenhum outro complemento é afetado.

## Licença

GNU General Public License versão 2. Autor: Naxedim.
