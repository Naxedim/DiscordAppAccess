# Discord App Access

Torna os dois aplicativos de desktop do Discord utilizáveis com o NVDA: o novo aplicativo (Phoenix) e o mais antigo. Funciona em todos os idiomas do Discord. Requer o NVDA 2025.1 ou posterior.

## Duas formas de usar o Discord

No novo aplicativo, pressione NVDA+alt+n para alternar entre as duas, a qualquer momento; o NVDA diz qual está ativa. A escolha é mantida depois que o NVDA é reiniciado.

- A forma do complemento (ativada por padrão): modo de navegação, como em uma página da web, com todas as melhorias descritas abaixo.
- A forma própria do Discord: o complemento não cria nenhuma página. Você se move com as teclas do próprio Discord (Tab, setas, F6), e todas as teclas do Discord chegam a ele, como Q, R ou E em uma mensagem.

A mesma escolha está nas configurações do NVDA, categoria Discord App Access: “Usar o modo de navegação no novo aplicativo do Discord”. O aplicativo antigo já é uma página da web: ele sempre mantém o modo de navegação, e nele basta NVDA+espaço para usar as teclas do próprio Discord.

## Teclas

Estas teclas funcionam somente no Discord. As que começam com NVDA+alt podem ser alteradas: estando no Discord, abra o menu do NVDA, Preferências, Definir comandos, categoria Discord.

- NVDA+F5: ler novamente a janela inteira (novo aplicativo).
- NVDA+F7: lista de títulos, links, botões e outros elementos (novo aplicativo).
- Escape: fechar a caixa de diálogo em que você está; no campo de mensagem, voltar ao modo de navegação.
- Ctrl+End: na lista de mensagens, ir para a última mensagem.
- Applications ou Shift+F10: menu do elemento em que você está; em uma palavra com erro ortográfico, as correções.
- NVDA+alt+f: listar os erros de ortografia do campo de mensagem.
- NVDA+alt+p: em um canal de voz, dizer o ping; pressionado duas vezes, também a média e a perda de pacotes (novo aplicativo).
- NVDA+alt+i: ler a última mensagem e depois as anteriores; NVDA+alt+o volta em direção à última. Você fica onde está, mesmo no meio de uma frase (novo aplicativo).
- NVDA+alt+a: ler automaticamente as mensagens novas, ou parar (novo aplicativo).
- NVDA+alt+e: dizer quem está digitando (novo aplicativo).
- NVDA+alt+v: colocar uma âncora no canal ou servidor em que você está, ou removê-la; NVDA+alt+d: lista das âncoras; NVDA+alt+q e NVDA+alt+w: âncora anterior e próxima (novo aplicativo, experimental, desativado por padrão).
- Ctrl+Shift+M e Ctrl+Shift+D: teclas do Discord para microfone e som; o NVDA diz o que mudou.
- Ctrl+6: abrir o 6º servidor, em teclados em que essa tecla dá "-" (AZERTY francês).
- NVDA+alt+m: voltar à última opção do menu (aplicativo antigo).
- NVDA+alt+r: salvar um relatório anônimo sobre o elemento atual.
- NVDA+alt+n: alternar entre a forma do complemento e a forma própria do Discord, modo de navegação ativado ou desativado (novo aplicativo).

## Configurações

Nas configurações do NVDA, a categoria Discord App Access tem doze opções e dois botões:

- Usar o modo de navegação no novo aplicativo do Discord (ativada por padrão). Quando está desativada, o complemento não cria nenhuma página: você usa o acesso por teclado do próprio Discord (Tab, setas, F6), e todas as teclas do Discord chegam a ele, como Q, R ou E em uma mensagem. NVDA+alt+n faz o mesmo. O aplicativo antigo não muda.
- Foco ao abrir um canal (“No campo de mensagem” por padrão): nos dois aplicativos. Em um canal onde não se pode escrever, a primeira opção lê a última mensagem.
- Ler automaticamente as mensagens novas do canal aberto (desativado por padrão): o NVDA diz o autor e o texto de cada mensagem que chega, enquanto você continua no campo de mensagem. Em um canal muito ativo, ele fala com frequência. NVDA+alt+a faz o mesmo.
- Anunciar as mensagens novas como (“Autor e texto” por padrão): o autor e o texto, somente o autor ou somente um som curto.
- Número máximo de mensagens novas lidas de uma vez (5 por padrão, de 1 a 20): quando chegam mais de uma vez, o NVDA diz quantas são e depois lê somente as últimas.
- Tamanho das mensagens novas (“Mensagem inteira” por padrão): o NVDA interrompe mensagens longas após 100, 200, 500 ou 1000 caracteres e diz que a mensagem foi cortada. NVDA+alt+i sempre lê a mensagem inteira.
- Horário das mensagens (“Ao ler as mensagens novamente” por padrão): nunca é dito, é dito com NVDA+alt+i e NVDA+alt+o, ou é sempre dito, também quando uma mensagem chega.
- Dizer quem está digitando na conversa aberta (ativado por padrão), como no aplicativo antigo.
- Idioma do corretor ortográfico (“Automático” por padrão, o idioma do NVDA): um dos idiomas para os quais o Windows tem um dicionário.
- Usar âncoras em canais e servidores (experimental, desativado por padrão): somente no novo aplicativo. Uma âncora marca um canal ou um servidor para que você o encontre de novo rapidamente. Na lista (NVDA+alt+d), Enter abre a âncora, mesmo em outro servidor, e Delete a remove. A lista é uma árvore: cada servidor, com seus canais abaixo. NVDA+alt+q e NVDA+alt+w apenas movem o foco, entre as âncoras do servidor aberto. Você nunca entra em um canal de voz automaticamente: o foco vai até ele, e é você quem pressiona Enter. As âncoras são salvas somente no seu computador.
- Procurar atualizações no GitHub automaticamente (não é mostrada quando o complemento vem da Add-on Store).
- Oferecer também pré-lançamentos (desativada por padrão; não é mostrada quando o complemento vem da Add-on Store). As versões de pré-lançamento são versões de teste publicadas no GitHub antes da oficial. Elas são menos testadas e podem ter mais erros do que as versões estáveis.
- Procurar uma versão estável e Procurar um pré-lançamento: dois botões que consultam o GitHub na hora (não são mostrados quando o complemento vem da Add-on Store).

## Novo aplicativo

- O acesso por teclado do próprio Discord funciona: F6 move entre suas áreas e Tab entre os elementos. O complemento adiciona o modo de navegação por cima, como no aplicativo antigo.
- Nas janelas do Discord (mensagens fixadas, caixa de entrada), a mensagem sob o cursor do NVDA recebe o mouse por cima, de modo que os botões que só aparecem sob o mouse, como “Ir para”, podem ser alcançados. O Discord precisa estar em primeiro plano.
- O modo de navegação funciona como em uma página da web: setas, teclas de navegação rápida (H para mensagens, D para regiões, B para botões, K para links, E para campos de edição, I para itens de lista), Enter para ativar.
- A página acompanha o Discord sozinha: novas mensagens, mudanças de canal.
- Ao mudar de canal, o foco vai para o campo de mensagem; onde não se pode escrever, o cursor vai para a última mensagem.
- As mensagens mais antigas são carregadas quando você chega ao topo de um canal; listas longas (amigos, membros) são carregadas quando você chega ao fim delas.
- Enter em um servidor ou em uma mensagem direta abre-o; em uma categoria de canais, recolhe ou expande.
- Palavras com erro ortográfico tocam o som de erro do NVDA enquanto você digita.
- Microfone e som são interruptores: pressione X para chegar a eles.
- Vírgula e Shift+vírgula saltam para o fim ou o início de uma lista ou mensagem.
- Se o Discord travar, o NVDA avisa em vez de travar junto com ele.

## Aplicativo antigo

- Os menus de contexto são lidos por inteiro; no controle deslizante de volume do usuário, esquerda e direita alteram o volume, e para cima e para baixo percorrem o menu.
- A lista de servidores muda sozinha para o modo de foco.
- Ao mudar de canal, o foco vai para o campo de mensagem, não para a lista de membros, e o modo de navegação continua ativado: pressione Enter para escrever.

## Atualizações

Sempre que o NVDA inicia e, depois, a cada 3 horas, o complemento verifica no GitHub se há uma nova versão e pergunta antes de instalá-la: agora, amanhã, em 3 dias ou em 7 dias. Fechar a pergunta a adia por um dia. Com “Oferecer também pré-lançamentos” marcada, ele também oferece versões de teste e diz isso na pergunta. As versões de pré-lançamento são menos testadas e podem ter mais erros do que as versões estáveis. Não há verificação quando ele foi instalado pela Add-on Store: a Store o atualiza.

## Relatar um problema

Pressione NVDA+alt+r no elemento em que o problema acontece. O relatório é salvo em `%APPDATA%\nvda\discordAppAccess-reports`. Ele é anônimo: nomes de pessoas, servidores e canais, mensagens e números são substituídos por códigos neutros (m1, m2, 0) antes de o arquivo ser salvo. Envie-o com uma descrição no [GitHub](https://github.com/Naxedim/DiscordAppAccess/issues).

Perguntas, ideias e comentários são bem-vindos nas [discussões](https://github.com/Naxedim/DiscordAppAccess/discussions).

## Licença

GNU General Public License version 2. Autor: Naxedim.

## Notas de versão

A versão mais recente vem primeiro.

### 1.5.1

#### Novidades

- Novo aplicativo: você escolhe como as mensagens novas são anunciadas (autor e texto, somente o autor ou um som), quantas são lidas de uma vez e qual tamanho podem ter.
- Novo aplicativo: você escolhe quando o horário das mensagens é dito.
- Novo aplicativo: você escolhe o idioma do corretor ortográfico.
- Os dois aplicativos: você escolhe para onde vai o foco ao abrir um canal (campo de mensagem, última mensagem ou onde o Discord o coloca).
- Novo aplicativo, experimental: âncoras em canais e servidores, para encontrá-los de novo rapidamente. Ative-as nas configurações.

#### Correções

- Novo aplicativo: uma palavra com erro ortográfico é substituída mais cedo depois que você escolhe a correção.

### 1.5.0

#### Novidades

- Novo aplicativo: o NVDA pode ler as mensagens novas do canal aberto assim que chegam. Desativado por padrão; NVDA+alt+a ativa ou desativa.
- Novo aplicativo: NVDA+alt+i e NVDA+alt+o releem as últimas mensagens sem sair do campo de mensagem.
- Novo aplicativo: o NVDA diz quem está digitando, como no aplicativo antigo; NVDA+alt+e diz isso quando você pede.
- Aplicativo antigo: NVDA+alt+n e NVDA+alt+p dizem que são para o novo aplicativo.

#### Correções

- Novo aplicativo: depois de NVDA+alt+n, o modo de navegação funciona na hora.
- Novo aplicativo: ao mudar de canal, o foco vai para o campo de mensagem sem ser tirado de você se você já estiver fazendo outra coisa.
- Novo aplicativo: quando o Discord trava, o NVDA não espera mais junto com ele e avisa que o Discord não está respondendo.
- Novo aplicativo: o texto que você acabou de enviar não é mais lido de novo.
- Novo aplicativo: K, B e F colocam o cursor no próprio elemento, não mais logo antes dele.
- Novo aplicativo: NVDA+F7 organiza os títulos por nível e age sobre o elemento escolhido mesmo que a página tenha mudado.
- Novo aplicativo: a leitura contínua não rola mais as mensagens enquanto as lê.
- Novo aplicativo: a volta às mensagens recentes para assim que você faz outra coisa.
- Novo aplicativo: pressionado duas vezes, NVDA+alt+p lê somente os detalhes da voz.
- Novo aplicativo: NVDA+alt+r sempre grava um relatório, mesmo quando a página não pode ser lida.
- Os dois aplicativos: as atualizações são realmente procuradas a cada 3 horas, e de novo após 5 minutos quando não há rede.
- Os dois aplicativos: quando uma atualização é oferecida, o foco fica em Amanhã, para que um Enter digitado nesse momento não a instale; a pergunta é dita de novo quando você volta à janela dela.
- Os dois aplicativos: uma atualização já instalada não é mais oferecida de novo antes de o NVDA reiniciar.

### 1.4.2

#### Novidades

- Novo aplicativo: leitura mais rápida; uma nova mensagem ou uma reação atualiza apenas a parte da janela em que acontece.
- Novo aplicativo: os campos de pesquisa (pesquisa no servidor, Ctrl+K, emoji) são campos de edição; a tecla E leva até eles.
- Novo aplicativo: NVDA+alt+p diz o ping na hora; pressionado duas vezes, também a média e a perda de pacotes.
- Novo aplicativo: a tecla D alcança todas as regiões do Discord, e o canal aberto é anunciado como a página atual.
- Novo aplicativo: uma opção de menu que abre outras opções é anunciada como submenu.
- Aplicativo antigo: ao mudar de canal, o foco vai para o campo de mensagem em vez da lista de membros.
- Aplicativo antigo: ao mudar de canal, o modo de navegação continua ativado no campo de mensagem; pressione Enter para escrever.
- Aplicativo antigo: NVDA+alt+n e a configuração do modo de navegação não se aplicam mais a ele; ele sempre mantém o modo de navegação.
- Os dois aplicativos: onde não se pode escrever, o cursor vai para a última mensagem e o NVDA a lê.
- Os dois aplicativos: dois botões nas configurações, para procurar uma versão estável ou um pré-lançamento.
- Os dois aplicativos: as atualizações são procuradas sempre que o NVDA inicia e a cada 3 horas; a pergunta pode ser adiada por 1, 3 ou 7 dias, e fechá-la a adia por um dia.
- Os dois aplicativos: os relatórios não guardam nada dos textos, nem mesmo o tamanho das palavras.
- Este guia tem notas de versão.

#### Correções

- Novo aplicativo: ao mudar de canal, o foco vai para o campo de mensagem de forma mais confiável.
- Novo aplicativo: Ctrl+End na lista de mensagens sempre vai para a última mensagem, e muito mais rápido.
- Novo aplicativo: nenhuma palavra de uma mensagem é mais perdida ou cortada.
- Novo aplicativo: as mensagens da caixa de entrada são lidas com o horário, e o nome não é mais lido duas vezes.
- Novo aplicativo: quando o elemento sob o cursor desaparece, o cursor fica perto do mesmo lugar.
- Novo aplicativo: a tecla Applications abre o menu do elemento certo mesmo quando ele está fora da tela e depois volta ao mesmo lugar.
- Novo aplicativo: atividades, tags de servidor e cartões de links são lidos por inteiro.

### 1.4.0

#### Novidades

- Os dois aplicativos: NVDA+alt+n alterna entre o modo de navegação do complemento e o acesso por teclado do próprio Discord.
- Os dois aplicativos: categoria Discord App Access nas configurações do NVDA.
- Os dois aplicativos: este guia, nos 30 idiomas do Discord.
- Os dois aplicativos: os relatórios são anônimos.
- Novo aplicativo: ao mudar de servidor ou de canal, o foco vai para o campo de mensagem.
- Novo aplicativo: depois de rolar para cima, um botão após a lista de mensagens volta às mensagens recentes; Ctrl+End faz o mesmo.
- Novo aplicativo: vírgula e Shift+vírgula saltam para o fim ou o início de uma lista ou mensagem.
- Novo aplicativo: Ctrl+6 abre o 6º servidor em teclados em que essa tecla dá "-".
- Novo aplicativo: Enter recolhe ou expande uma categoria de canais e abre botões que têm um menu.
- Novo aplicativo: Escape fecha a caixa de entrada, as configurações e outras caixas de diálogo; no campo de mensagem, volta ao modo de navegação.
- Novo aplicativo: os botões que só aparecem sob o mouse, como “Ir para”, podem ser alcançados.
- Novo aplicativo: NVDA+alt+p diz o ping em um canal de voz.
- Novo aplicativo: se o Discord travar, o NVDA avisa em vez de travar junto com ele.

#### Correções

- Novo aplicativo: a digitação no campo de mensagem não atrasa mais.
- Novo aplicativo: mensagens com várias linhas são lidas por inteiro, linha por linha.
- Novo aplicativo: uma mensagem que vem depois de outra da mesma pessoa diz o seu horário.
- Novo aplicativo: o texto de uma mensagem editada não é mais lido como um título.
- Novo aplicativo: mensagens mais antigas e listas longas (amigos, membros) são carregadas por completo conforme você as lê.
- Novo aplicativo: as mensagens diretas não lidas no topo da lista de servidores ficam uma por linha, e cada uma pode ser aberta.
- Novo aplicativo: Enter não pode mais enviar um rascunho por engano.
- Novo aplicativo: depois de enviar uma mensagem, a última palavra dela não é mais unida à primeira palavra da seguinte.
- Novo aplicativo: a duração da chamada não interrompe mais a fala.
- Novo aplicativo: nas configurações, o botão de opção escolhido é anunciado como marcado e os valores são lidos uma vez.

### 1.3.1

#### Novidades

- Os dois aplicativos: NVDA+alt+f lista os erros de ortografia do campo de mensagem.
- Novo aplicativo: palavras com erro ortográfico tocam um som enquanto você digita, e a tecla Applications oferece correções.
- Novo aplicativo: as mensagens mais antigas são carregadas quando você chega ao topo de um canal.

#### Correções

- Novo aplicativo: no campo de mensagem, a tecla Applications abre o menu da palavra no cursor.
- Novo aplicativo: o texto do campo de mensagem é lido apenas uma vez.

### 1.3.0

#### Novidades

- Suporte ao novo aplicativo do Discord (Phoenix): modo de navegação como em uma página da web, com teclas de navegação rápida, títulos e regiões, em uma página que acompanha o Discord sozinha.
- Novo aplicativo: Enter em um servidor ou em uma mensagem direta abre-o.
- Novo aplicativo: microfone e som são interruptores; Ctrl+Shift+M e Ctrl+Shift+D dizem o que mudou.
- Novo aplicativo: a tecla Applications abre o menu do elemento em que você está.

### 1.2.1

#### Correções

- A pergunta sobre a atualização não trava mais o NVDA e é lida antes dos botões.

### 1.2.0

#### Correções

- O complemento funciona junto com o complemento Discord Message Hotkeys.

### 1.1.0

#### Novidades

- O complemento verifica atualizações uma vez por dia; você pode instalar na hora ou ser perguntado novamente amanhã ou em 7 dias.

### 1.0.0

Primeira versão pública, para o aplicativo antigo.

#### Novidades

- Os menus de contexto são lidos por inteiro; no controle deslizante de volume do usuário, para cima e para baixo percorrem o menu.
- A lista de servidores muda sozinha para o modo de foco.
- Os botões de câmera, compartilhamento de tela e atividade dizem o que fazem.
- O complemento fala os 30 idiomas do Discord e verifica atualizações no GitHub.
