"""
Script para enviar mensagem via Telegram usando a biblioteca Telethon.

CONFIGURAÇÃO:
1. Instale a dependência:
       pip install telethon

2. Obtenha suas credenciais da API do Telegram:
   - Acesse https://my.telegram.org
   - Faça login com seu número de telefone
   - Vá em "API Development Tools"
   - Crie um novo app e copie o API_ID e API_HASH

3. Preencha as variáveis abaixo com seus dados e execute o script.

AVISO: Use este script apenas para enviar mensagens a pessoas que consentiram
em recebê-las. Spam viola os Termos de Uso do Telegram e pode resultar em
banimento da conta.
"""

import time
from telethon.sync import TelegramClient
from telethon.tl.functions.contacts import ImportContactsRequest
from telethon.tl.types import InputPhoneContact

# ─────────────────────────────────────────────
# ⚙️  CONFIGURAÇÃO — preencha aqui
# ─────────────────────────────────────────────
API_ID   =            # substitua pelo seu API ID (número inteiro)
API_HASH = ""          # substitua pelo seu API Hash (string)
NUMERO_DESTINO = ""   # número com código do país
DELAY = 1.5            # segundos de espera entre cada mensagem
# ─────────────────────────────────────────────

MENSAGEM = """🟢 SHREK — A História Completa 🟢
Era uma vez, num reino muito, muito distante, um ogro solitário chamado Shrek.
Ele vivia num pântano escuro e pantanoso no reino de Duloc, completamente sozinho e assim preferia estar.
Shrek era enorme, verde, assustador — e adorava sua privacidade mais do que qualquer coisa no mundo.
Seu pântano era seu lar, seu refúgio, seu santuário. Ninguém se atrevia a entrar. Ninguém... até agora.
O lorde Farquaad era o governante tirano do reino de Duloc, um homenzinho baixinho com grandes ambições.
Farquaad sonhava em se tornar rei, mas para isso precisava se casar com uma princesa de verdade.
Porém, havia um problema: ele odiava os personagens de contos de fadas e os baniu de Duloc.
Fadas, duendes, três porquinhos, chapeuzinho vermelho, pinóquio — todos foram expulsos e jogados no pântano de Shrek!
De repente, o pântano tranquilo de Shrek virou uma espécie de campo de refugiados de contos de fadas.
Shrek ficou furioso! Ele foi até o castelo de Farquaad exigir de volta sua casa.
Farquaad, esperto e cruel, propôs um acordo: Shrek resgataria a princesa Fiona e em troca receberia seu pântano de volta.
A princesa Fiona estava presa numa torre altíssima, guardada por uma dragoa feroz que cuspía fogo.
Shrek relutou, mas aceitou o acordo — ele queria seu pântano de volta a qualquer custo.
Na saída, ele ganhou um companheiro indesejado: o Burro, um asinino falastrão, animado e impossível de se livrar.
O Burro era o tipo de criatura que falava sem parar, cantava sem motivo e nunca captava a dica de ir embora.
Juntos — muito a contragosto de Shrek — os dois partiram em direção ao Castelo de Duloc.
A jornada foi longa, cheia de discussões, momentos hilários e uma amizade que nascia sem que nenhum dos dois percebesse.
Ao chegarem ao castelo, enfrentaram a dragoa — uma criatura enorme e aterrorizante que cuspía labaredas.
O Burro, no entanto, conseguiu encantar a dragoa com seu jeito carismático... e ela se apaixonou por ele! 🐉❤️🫏
Com a dragoa distraída, Shrek subiu a torre e encontrou a princesa Fiona dormindo elegantemente.
Fiona acordou esperando um príncipe encantado em armadura brilhante — e encontrou um ogro verde e fedorento.
Ela protestou! Isso não era o resgate que ela havia imaginado a vida toda!
Shrek não tinha tempo para romantismo — ele a jogou no ombro e saiu correndo com o Burro.
No caminho de volta, Fiona foi se revelando: ela não era a princesa delicada que parecia.
Ela sabia lutar, era sarcástica, engraçada, prática — e escondia um segredo enorme.
Toda noite, ao pôr do sol, Fiona se transformava em ogra. Ao nascer do sol, voltava a ser humana.
Um feitiço antigo a condenava a viver entre duas formas, esperando o beijo do verdadeiro amor para se libertar.
Durante a viagem, Shrek e Fiona começaram a se aproximar de verdade, compartilhando piadas e momentos genuínos.
O Burro, perspicaz do seu jeito, percebeu que os dois estavam se apaixonando — embora nenhum admitisse.
Mas Shrek overheard uma conversa de Fiona e mal interpretou tudo: achou que ela o achava um monstro.
Magoado e com o coração partido, Shrek entregou Fiona a Farquaad e voltou para seu pântano sozinho.
O pântano estava vazio outra vez. Silencioso. Mas desta vez, o silêncio doía.
O Burro foi atrás de Shrek e o confrontou: ele havia fugido sem ouvir a verdade!
Shrek percebeu o erro — Fiona estava falando dele com admiração, não com desprezo!
Era o dia do casamento de Fiona com Farquaad. A cerimônia estava prestes a começar no grande salão.
Shrek e o Burro montaram na dragoa e voaram a toda velocidade em direção a Duloc!
Eles chegaram no último momento — Shrek irrompeu pelo vitral da catedral gritando o nome de Fiona!
Farquaad ficou furioso e ordenou a prisão de Shrek. Mas Fiona tinha algo a dizer primeiro.
O sol estava se pondo. O feitiço começou a agir. Fiona se transformou em ogra diante de todos.
Farquaad, horrorizado com a "verdadeira forma" de Fiona, a rejeitou publicamente e chamou de monstro.
Foi o erro fatal dele. A dragoa, ainda apaixonada pelo Burro, entrou pela janela e devorou Farquaad inteiro! 🐲
Com o tirano eliminado, Shrek e Fiona se olharam. O beijo do verdadeiro amor finalmente aconteceu.
Mas a transformação foi surpreendente: em vez de Fiona virar humana, ela ficou permanentemente como ogra!
Porque sua "forma verdadeira" era aquela revelada pelo amor — e o amor verdadeiro a via como ogra e tudo.
Os dois se casaram num humilde e belo casamento no pântano, celebrado por todos os personagens de contos de fadas.
O Burro dançou, a dragoa chorou de emoção, e o pântano nunca mais foi o mesmo — no bom sentido.
Shrek aprendeu que não precisava estar sozinho para ser feliz. Fiona aprendeu a amar quem ela realmente era.
E assim, o ogro que nunca quis ninguém por perto encontrou a família que nunca soube que precisava.
🎬 Shrek (2001) — DreamWorks Animation — Um clássico eterno para todas as idades! 💚
"""

def main():
    if API_ID == 0 or API_HASH == "":
        print("❌ Preencha API_ID e API_HASH antes de executar o script.")
        return

    with TelegramClient("sessao_telegram", API_ID, API_HASH) as client:
        print("✅ Conectado ao Telegram!")

        # Importa o contato forçadamente para o Telegram reconhecer o número
        print("📋 Importando contato...")
        contato = InputPhoneContact(
            client_id=0,
            phone=NUMERO_DESTINO,
            first_name="Destinatário",
            last_name=""
        )
        resultado = client(ImportContactsRequest([contato]))

        if resultado.users:
            usuario = resultado.users[0]
            print(f"👤 Usuário encontrado: {usuario.first_name} (ID: {usuario.id})")

            # Divide a mensagem em linhas e envia uma por uma
            linhas = [linha for linha in MENSAGEM.strip().split("\n") if linha.strip()]
            print(f"📤 Enviando {len(linhas)} mensagens...\n")

            for i, linha in enumerate(linhas, 1):
                client.send_message(usuario, linha)
                print(f"  ✅ [{i}/{len(linhas)}] {linha[:60]}")
                time.sleep(DELAY)  # aguarda entre cada mensagem

            print(f"\n📨 Todas as {len(linhas)} mensagens enviadas para {NUMERO_DESTINO}!")
        else:
            print("❌ Número não encontrado no Telegram. A pessoa pode não ter conta ativa.")

if __name__ == "__main__":
    main()