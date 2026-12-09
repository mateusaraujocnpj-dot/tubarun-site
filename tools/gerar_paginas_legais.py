"""Gera privacidade.html, termos.html e trocas-e-cancelamentos.html.
Para atualizar dados da empresa, edite EMPRESA e rode: python3 tools/gerar_paginas_legais.py
"""
import os, html

EMPRESA = {
    "nome": "Tubarun",
    "razao_social": None,   # ex.: "Tubarun Assessoria Esportiva Ltda"  (pendente)
    "cnpj": None,           # ex.: "00.000.000/0001-00"                (pendente)
    "responsavel": "Nilton Santos",
    "endereco": "Av. Beira-Mar, 14, Pontal do Paraná – PR",
    "email": "tubarun.assessoria@gmail.com",
    "whats_geral": ("(41) 99646-3252", "5541996463252"),
    "atualizado": "8 de dezembro de 2026",
}

E = EMPRESA
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def ident():
    linhas = []
    if E["razao_social"]:
        linhas.append(f"<strong>{E['razao_social']}</strong>")
    if E["cnpj"]:
        linhas.append(f"CNPJ {E['cnpj']}")
    linhas.append(E["endereco"])
    linhas.append(f'E-mail: <a href="mailto:{E["email"]}">{E["email"]}</a>')
    linhas.append(f'WhatsApp: <a href="https://wa.me/{E["whats_geral"][1]}" target="_blank" rel="noopener">{E["whats_geral"][0]}</a>')
    return "<br>".join(linhas)

CSS = """
@font-face{font-family:'Inter Tight';font-weight:400;font-display:swap;src:url(assets/fonts/inter-tight-latin-400-normal.woff2) format('woff2')}
@font-face{font-family:'Inter Tight';font-weight:600;font-display:swap;src:url(assets/fonts/inter-tight-latin-600-normal.woff2) format('woff2')}
@font-face{font-family:'Inter Tight';font-weight:700;font-display:swap;src:url(assets/fonts/inter-tight-latin-700-normal.woff2) format('woff2')}
*{box-sizing:border-box}
body{margin:0;font-family:'Inter Tight',system-ui,sans-serif;color:#111;background:#fff;line-height:1.65;font-size:17px}
a{color:#0b6b50}
a:focus-visible,button:focus-visible{outline:3px solid #50D0A8;outline-offset:3px;border-radius:6px}
.skip-link{position:absolute;left:12px;top:-60px;background:#000;color:#fff;padding:12px 18px;border-radius:9px;font-weight:600;text-decoration:none}
.skip-link:focus{top:12px}
header{position:sticky;top:0;background:#fff;border-bottom:1px solid #eee;z-index:10}
.bar{max-width:880px;margin:0 auto;padding:14px 24px;display:flex;align-items:center;justify-content:space-between;gap:16px}
.bar img{height:28px;width:auto;display:block}
.back{display:inline-flex;align-items:center;gap:8px;background:#000;color:#fff;text-decoration:none;font-weight:600;font-size:15px;padding:10px 16px;border-radius:9px}
main{max-width:880px;margin:0 auto;padding:48px 24px 72px}
.kicker{color:#0b6b50;font-weight:700;letter-spacing:.08em;text-transform:uppercase;font-size:13px;margin:0}
h1{font-size:clamp(32px,6vw,48px);line-height:1.05;margin:10px 0 8px;letter-spacing:-.02em;text-transform:uppercase}
.upd{color:#555;font-size:15px;margin:0 0 32px}
h2{font-size:22px;margin:40px 0 10px;letter-spacing:-.01em}
h3{font-size:18px;margin:24px 0 6px}
ul{padding-left:22px}
li{margin:6px 0}
.box{background:#f4faf8;border:1px solid #cdeee3;border-radius:18px;padding:20px 22px;margin:20px 0}
.toc{background:#fafafa;border:1px solid #eee;border-radius:18px;padding:18px 22px}
.toc ol{margin:6px 0 0;padding-left:20px}
footer{background:#000;color:#ddd;font-size:15px}
footer .in{max-width:880px;margin:0 auto;padding:32px 24px;display:flex;flex-wrap:wrap;gap:12px 28px;justify-content:space-between}
footer a{color:#fff}
footer nav{display:flex;flex-wrap:wrap;gap:8px 20px}
"""

def page(slug, kicker, titulo, corpo):
    doc = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titulo} — Tubarun</title>
<meta name="description" content="{titulo} da Tubarun.">
<link rel="icon" href="favicon.ico" sizes="any">
<link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">
<style>{CSS}</style>
</head>
<body>
<a class="skip-link" href="#conteudo">Pular para o conteúdo</a>
<header><div class="bar"><a href="./" aria-label="Tubarun — voltar ao início"><img src="assets/img/logo_menu.webp" alt="Tubarun" width="125" height="28"></a><a class="back" href="./">← Voltar ao site</a></div></header>
<main id="conteudo">
<p class="kicker">{kicker}</p>
<h1>{titulo}</h1>
<p class="upd">Última atualização: {E['atualizado']}</p>
{corpo}
</main>
<footer><div class="in"><span>© 2026 Tubarun. Todos os direitos reservados.</span>
<nav aria-label="Páginas legais"><a href="privacidade.html">Privacidade</a><a href="termos.html">Termos de uso</a><a href="trocas-e-cancelamentos.html">Trocas e cancelamentos</a></nav></div></footer>
</body>
</html>
"""
    open(os.path.join(ROOT, slug), "w", encoding="utf-8").write(doc)


PRIVACIDADE = f"""
<div class="box"><strong>Resumo.</strong> Este site não usa cookies, não tem formulários e não usa ferramentas de rastreamento ou publicidade (como Google Analytics ou Pixel do Facebook). As fontes e imagens ficam no nosso próprio servidor. Os dados pessoais que recebemos são os que você decide nos enviar quando fala com a gente, por exemplo pelo WhatsApp.</div>

<h2>1. Quem é responsável pelos seus dados</h2>
<p>A Tubarun (academia, assessoria esportiva, eventos esportivos e loja), sob responsabilidade de {E['responsavel']}, é a controladora dos dados pessoais tratados a partir deste site, nos termos da Lei Geral de Proteção de Dados (Lei nº 13.709/2018 – LGPD).</p>
<p>{ident()}</p>
<p><strong>Canal de privacidade (encarregado):</strong> para qualquer assunto sobre seus dados, escreva para <a href="mailto:{E['email']}">{E['email']}</a>.</p>

<h2>2. Quais dados tratamos</h2>
<h3>2.1 Ao navegar no site</h3>
<p>O site não coleta dados por conta própria: não há cookies, formulários, cadastro, login ou ferramentas de análise de audiência. Como acontece com qualquer site, o servidor de hospedagem registra automaticamente informações técnicas de acesso (endereço IP, data e hora, página acessada e tipo de navegador). Esses registros servem para segurança e funcionamento do site e são guardados pelo prazo de 6 meses exigido pelo Marco Civil da Internet (Lei nº 12.965/2014, art. 15).</p>
<h3>2.2 Quando você fala com a gente</h3>
<p>Os botões do site abrem uma conversa no WhatsApp. Nesse caso tratamos os dados que você mesmo envia, como nome, número de telefone e o conteúdo da mensagem, para responder dúvidas, passar informações, fazer orçamentos, matrículas, inscrições e vendas.</p>
<h3>2.3 Alunos, atletas e clientes</h3>
<p>Se você contratar algum serviço ou produto, podemos tratar os dados necessários para isso, como nome, CPF, contato, endereço de entrega, dados de pagamento e, quando a atividade física exigir, informações de saúde (por exemplo, atestado ou questionário de prontidão para atividade física). Pedimos apenas o que for necessário para a finalidade.</p>
<h3>2.4 Fotos e vídeos</h3>
<p>Treinos, eventos e encontros podem ser fotografados ou filmados e divulgados no site e nas redes da Tubarun. Usamos imagens de pessoas com autorização e, no caso de crianças e adolescentes, com autorização dos pais ou responsáveis. Se você aparece em alguma imagem e quer que ela seja retirada, peça pelo e-mail acima que removemos.</p>

<h2>3. Para que e com qual base legal</h2>
<ul>
<li><strong>Responder contatos e preparar contratações:</strong> procedimentos preliminares e execução de contrato (LGPD, art. 7º, V).</li>
<li><strong>Prestar os serviços e entregar produtos:</strong> execução de contrato (art. 7º, V).</li>
<li><strong>Emitir documentos fiscais e cumprir a lei:</strong> cumprimento de obrigação legal (art. 7º, II), incluindo a guarda dos registros de acesso.</li>
<li><strong>Dados de saúde para a prática segura de atividade física:</strong> tutela da saúde ou seu consentimento específico (art. 11).</li>
<li><strong>Divulgação de imagens:</strong> sua autorização (art. 7º, I), que pode ser revogada a qualquer momento.</li>
<li><strong>Segurança do site e prevenção a fraudes:</strong> legítimo interesse (art. 7º, IX).</li>
</ul>
<p>Não vendemos nem alugamos dados pessoais e não usamos seus dados para publicidade de terceiros.</p>

<h2>4. Com quem compartilhamos</h2>
<p>Somente com quem precisa deles para o serviço funcionar:</p>
<ul>
<li>empresas de hospedagem do site (TurboCloud, no Brasil, e Vercel, nos Estados Unidos);</li>
<li>o WhatsApp (Meta), quando você escolhe falar com a gente por lá, que segue a política de privacidade própria dele;</li>
<li>meios de pagamento, transportadoras e contabilidade, quando houver compra ou contratação;</li>
<li>autoridades públicas, quando a lei ou uma ordem judicial exigir.</li>
</ul>
<p>Alguns desses fornecedores podem armazenar dados fora do Brasil. Nesses casos, a transferência acontece nas hipóteses permitidas pelo art. 33 da LGPD.</p>

<h2>5. Por quanto tempo guardamos</h2>
<p>Pelo tempo necessário para a finalidade e para cumprir prazos legais (por exemplo, fiscais e de defesa em processos). Registros de acesso ao site: 6 meses. Conversas de contato que não viraram contratação são apagadas quando não forem mais necessárias.</p>

<h2>6. Seus direitos</h2>
<p>Você pode, a qualquer momento e sem custo, pedir pelo e-mail <a href="mailto:{E['email']}">{E['email']}</a>:</p>
<ul>
<li>confirmação de que tratamos seus dados e acesso a eles;</li>
<li>correção de dados incompletos, inexatos ou desatualizados;</li>
<li>anonimização, bloqueio ou eliminação de dados desnecessários ou tratados em desacordo com a lei;</li>
<li>portabilidade dos dados;</li>
<li>eliminação de dados tratados com seu consentimento e revogação desse consentimento;</li>
<li>informação sobre com quem compartilhamos seus dados.</li>
</ul>
<p>Respondemos em até 15 dias. Se não ficar satisfeito, você também pode reclamar à Autoridade Nacional de Proteção de Dados (ANPD), em <a href="https://www.gov.br/anpd" target="_blank" rel="noopener">gov.br/anpd</a>.</p>

<h2>7. Segurança</h2>
<p>O site funciona só com conexão segura (HTTPS) e adotamos medidas razoáveis para proteger os dados que recebemos. Nenhum sistema é totalmente imune a incidentes; se acontecer algum que possa trazer risco relevante a você, avisaremos você e a ANPD, como manda a lei.</p>

<h2>8. Crianças e adolescentes</h2>
<p>Dados de menores de 18 anos, inclusive imagens, só são tratados com autorização de pelo menos um dos pais ou responsável legal e sempre no melhor interesse da criança ou do adolescente.</p>

<h2>9. Mudanças nesta política</h2>
<p>Podemos atualizar esta política. A data da última atualização fica no topo da página.</p>
"""

TERMOS = f"""
<div class="box"><strong>Resumo.</strong> Este site apresenta a Tubarun e seus serviços. Preços, vagas, horários e estoque são confirmados no atendimento. A prática de atividade física deve ser feita com acompanhamento e liberação médica quando necessária.</div>

<h2>1. Sobre estes termos</h2>
<p>Ao usar este site você concorda com estes Termos de Uso e com a <a href="privacidade.html">Política de Privacidade</a>. O site é mantido pela Tubarun.</p>
<p>{ident()}</p>

<h2>2. O que o site oferece</h2>
<p>O site é informativo. Ele apresenta a academia, a assessoria esportiva, os eventos e a loja da Tubarun e leva você ao WhatsApp da área certa. Nenhuma compra, matrícula ou inscrição é concluída pelo site: tudo é combinado diretamente com a equipe, que informa preços, condições, prazos e disponibilidade antes de qualquer contratação.</p>

<h2>3. Informações, fotos e números</h2>
<ul>
<li>As fotos de produtos são ilustrativas; cores podem variar conforme a tela. Modelos, tamanhos e estoque são confirmados no atendimento.</li>
<li>As fotos de treinos e eventos mostram pessoas reais da comunidade Tubarun, publicadas com autorização.</li>
<li>Resultados esportivos e de saúde dependem de cada pessoa (rotina, dedicação, condição física). A Tubarun não promete resultados específicos.</li>
</ul>

<h2>4. Saúde e atividade física</h2>
<p>Antes de começar ou intensificar atividades físicas, recomendamos avaliação médica. Informe à equipe qualquer condição de saúde, lesão ou uso de medicação. Treinos da assessoria e da academia são orientados por profissionais de educação física, mas não substituem acompanhamento médico.</p>

<h2>5. Propriedade intelectual</h2>
<p>A marca Tubarun, a logo, os textos, fotos e o layout deste site pertencem à Tubarun ou são usados com autorização de seus titulares. Não é permitido copiar ou usar esse conteúdo para fins comerciais sem autorização por escrito.</p>

<h2>6. Links para outros serviços</h2>
<p>Os botões do site abrem o WhatsApp, serviço da Meta com termos e política de privacidade próprios. A Tubarun não controla serviços de terceiros.</p>

<h2>7. Disponibilidade do site</h2>
<p>Buscamos manter o site sempre no ar e com informações corretas, mas ele pode passar por manutenção ou ficar temporariamente fora do ar. Se encontrar algum erro, avise a gente.</p>

<h2>8. Lei aplicável</h2>
<p>Estes termos seguem as leis brasileiras, incluindo o Código de Defesa do Consumidor. Conflitos podem ser levados ao foro do domicílio do consumidor.</p>
"""

TROCAS = f"""
<div class="box"><strong>Resumo.</strong> Comprou sem ir até a Tubarun (por WhatsApp, por exemplo)? Você tem 7 dias, a contar do recebimento, para desistir e receber todo o valor de volta. Produto com defeito pode ser trocado, consertado ou devolvido dentro dos prazos do Código de Defesa do Consumidor.</div>

<h2>1. Loja e uniformes</h2>
<h3>1.1 Desistência da compra (direito de arrependimento)</h3>
<p>Nas compras feitas fora do estabelecimento, como pelo WhatsApp ou telefone, você pode desistir em até <strong>7 dias corridos</strong> a partir do recebimento do produto, sem precisar justificar (CDC, art. 49). Devolvemos o valor pago integralmente, incluindo o frete, pelo mesmo meio de pagamento ou por outro que você preferir.</p>
<p>Para pedir, fale com a equipe pelo WhatsApp <a href="https://wa.me/{E['whats_geral'][1]}" target="_blank" rel="noopener">{E['whats_geral'][0]}</a> ou pelo e-mail <a href="mailto:{E['email']}">{E['email']}</a>. A gente explica como fazer a devolução.</p>
<h3>1.2 Produto com defeito</h3>
<p>Se a peça apresentar defeito, avise em até <strong>90 dias</strong> do recebimento (CDC, art. 26). Se o defeito não for resolvido em até 30 dias, você escolhe entre a troca por outro produto, a devolução do valor pago ou o abatimento proporcional do preço (CDC, art. 18).</p>
<h3>1.3 Troca de tamanho ou cor</h3>
<p>Trocas de peças sem defeito, por tamanho ou cor, podem ser combinadas com a equipe, conforme disponibilidade em estoque. Para facilitar, a peça deve estar sem uso, com etiqueta.</p>

<h2>2. Academia e assessoria esportiva</h2>
<p>Planos, mensalidades, cancelamento e eventual reembolso seguem as condições informadas por escrito no momento da contratação. Quando a contratação for feita à distância, vale o mesmo direito de desistir em até 7 dias da contratação, com devolução integral do valor pago.</p>

<h2>3. Eventos esportivos</h2>
<p>Cada evento tem seu próprio regulamento, com regras de inscrição, transferência e cancelamento, informado antes da inscrição. Se o evento for cancelado pela organização, quem se inscreveu recebe o valor de volta ou pode escolher outra opção oferecida pela Tubarun.</p>

<h2>4. Prazo para devolver o dinheiro</h2>
<p>Depois que o pedido for aprovado, fazemos o estorno ou a transferência em até 10 dias úteis. Em compras no cartão de crédito, o crédito aparece conforme o fechamento da fatura definido pela operadora do cartão.</p>

<h2>5. Dúvidas</h2>
<p>{ident()}</p>
"""

page("privacidade.html", "LGPD", "Política de Privacidade", PRIVACIDADE)
page("termos.html", "Termos", "Termos de Uso", TERMOS)
page("trocas-e-cancelamentos.html", "Consumidor", "Trocas, Devoluções e Cancelamentos", TROCAS)
print("ok")
