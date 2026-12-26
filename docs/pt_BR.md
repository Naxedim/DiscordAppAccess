# Discord App Access

Torna os dois aplicativos de desktop do Discord utilizáveis com o NVDA: o novo aplicativo (Phoenix) e o mais antigo. Funciona em todos os idiomas do Discord. Requer o NVDA 2025.1 ou posterior.

## Duas formas de usar o Discord

Pressione NVDA+alt+n no Discord para alternar entre as duas, a qualquer momento; o NVDA diz qual está ativa. A escolha é mantida depois que o NVDA é reiniciado.

- A forma do complemento (ativada por padrão): modo de navegação, como em uma página da web, com todas as melhorias descritas abaixo.
- A forma própria do Discord: o complemento não cria nenhuma página. Você se move com as teclas do próprio Discord (Tab, setas, F6), e todas as teclas do Discord chegam a ele, como Q, R ou E em uma mensagem.

A mesma escolha está nas configurações do NVDA, categoria Discord App Access: “Usar o modo de navegação no Discord”.

## Teclas

Estas teclas funcionam somente no Discord. Elas podem ser alteradas em Comandos de entrada do NVDA, categoria Discord.

- NVDA+F5: ler novamente a janela inteira (novo aplicativo).
- NVDA+F7: lista de títulos, links, botões e outros elementos (novo aplicativo).
- Escape: fechar a caixa de diálogo em que você está; no campo de mensagem, voltar ao modo de navegação.
- Ctrl+End: na lista de mensagens, ir para a última mensagem.
- Applications ou Shift+F10: menu do elemento em que você está; em uma palavra com erro ortográfico, as correções.
- NVDA+alt+f: listar os erros de ortografia do campo de mensagem.
- NVDA+alt+p: em um canal de voz, dizer o ping; pressionado duas vezes, também a média e a perda de pacotes.
- Ctrl+Shift+M e Ctrl+Shift+D: teclas do Discord para microfone e som; o NVDA diz o que mudou.
- Ctrl+6: abrir o 6º servidor, em teclados em que essa tecla dá "-" (AZERTY francês).
- NVDA+alt+m: voltar à última opção do menu (aplicativo antigo).
- NVDA+alt+r: salvar um relatório anônimo sobre o elemento atual.
- NVDA+alt+n: alternar entre a forma do complemento e a forma própria do Discord (modo de navegação ativado ou desativado).

## Configurações

Nas configurações do NVDA, a categoria Discord App Access tem três opções:

- Usar o modo de navegação no Discord (ativada por padrão). Quando está desativada, o complemento não cria nenhuma página: você usa o acesso por teclado do próprio Discord (Tab, setas, F6), e todas as teclas do Discord chegam a ele, como Q, R ou E em uma mensagem. NVDA+alt+n faz o mesmo.
- Verificar atualizações no GitHub uma vez por dia (não é mostrada quando o complemento vem da Add-on Store).
- Oferecer também versões de pré-lançamento (desativada por padrão; não é mostrada quando o complemento vem da Add-on Store). As versões de pré-lançamento são versões de teste publicadas no GitHub antes da oficial. Elas são menos testadas e podem ter mais erros do que as versões estáveis.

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
- Ao mudar de canal, o foco vai para o campo de mensagem, não para a lista de membros.

## Atualizações

Uma vez por dia, o complemento verifica no GitHub se há uma nova versão e pergunta antes de instalá-la. Com “Oferecer também versões de pré-lançamento” marcada, ele também oferece versões de teste e diz isso na pergunta. As versões de pré-lançamento são menos testadas e podem ter mais erros do que as versões estáveis. Não há verificação quando ele foi instalado pela Add-on Store: a Store o atualiza.

## Relatar um problema

Pressione NVDA+alt+r no elemento em que o problema acontece. O relatório é salvo em `%APPDATA%\nvda\discordAppAccess-reports`. Ele é anônimo: nomes de pessoas, servidores e canais, mensagens e números são substituídos por códigos neutros (m1, m2, 0) antes de o arquivo ser salvo. Envie-o com uma descrição no [GitHub](https://github.com/Naxedim/DiscordAppAccess/issues).

Perguntas, ideias e comentários são bem-vindos nas [discussões](https://github.com/Naxedim/DiscordAppAccess/discussions).

## Licença

GNU General Public License version 2. Autor: Naxedim.
