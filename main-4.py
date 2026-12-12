import flet as ft
import json
from pathlib import Path
from datetime import datetime
import uuid

BASE_DIR = Path(__file__).resolve().parent
DATABASE = BASE_DIR / "database"

ARQUIVO_PRODUTOS = DATABASE / "produtos.json"
ARQUIVO_CLIENTES = DATABASE / "clientes.json"
ARQUIVO_PEDIDOS = DATABASE / "pedidos.json"

PRETO = "#101010"
CARD = "#1C1C1C"
CARD_CLARO = "#282828"
DOURADO = "#D4AF37"
PRATA = "#C0C0C0"
BRANCO = "#FFFFFF"
CINZA = "#A8A8A8"
VERDE = "#70C99B"
VERMELHO = "#E57373"

CATEGORIAS = [
    "Anéis", "Brincos", "Colares", "Gargantilhas",
    "Relógios", "Pulseiras", "Bolsas", "Sapatos", "Óculos"
]

def ler_json(caminho):
    if caminho.exists():
        try:
            with open(caminho, "r", encoding="utf-8") as arquivo:
                dados = json.load(arquivo)
                return dados if isinstance(dados, list) else []
        except (json.JSONDecodeError, OSError):
            return []
    return []

def salvar_json(caminho, dados):
    DATABASE.mkdir(parents=True, exist_ok=True)
    with open(caminho, "w", encoding="utf-8") as arquivo:
        json.dump(dados, arquivo, ensure_ascii=False, indent=4)

def gerar_id(prefixo):
    return prefixo + uuid.uuid4().hex[:6].upper()

def preparar_banco():
    DATABASE.mkdir(parents=True, exist_ok=True)
    produtos = ler_json(ARQUIVO_PRODUTOS)
    iniciais = [
        {"id": "P001", "nome": "Anel Dourado Elegance", "categoria": "Anéis", "descricao": "Anel delicado com acabamento dourado.", "preco": "149.90", "estoque": 10},
        {"id": "P002", "nome": "Brinco Golden Shine", "categoria": "Brincos", "descricao": "Brinco sofisticado para ocasiões especiais.", "preco": "89.90", "estoque": 15},
        {"id": "P003", "nome": "Colar Aura", "categoria": "Colares", "descricao": "Colar elegante com design minimalista.", "preco": "129.90", "estoque": 12},
        {"id": "P004", "nome": "Gargantilha Lumi", "categoria": "Gargantilhas", "descricao": "Gargantilha delicada com brilho especial.", "preco": "119.90", "estoque": 8},
        {"id": "P005", "nome": "Relógio Silver Classic", "categoria": "Relógios", "descricao": "Relógio moderno com acabamento prateado.", "preco": "249.90", "estoque": 7},
        {"id": "P006", "nome": "Pulseira Royal", "categoria": "Pulseiras", "descricao": "Pulseira sofisticada para complementar seu visual.", "preco": "99.90", "estoque": 14},
        {"id": "P007", "nome": "Bolsa Milano", "categoria": "Bolsas", "descricao": "Bolsa elegante para o dia a dia.", "preco": "329.90", "estoque": 5},
        {"id": "P008", "nome": "Sapato Classic", "categoria": "Sapatos", "descricao": "Sapato feminino com design refinado.", "preco": "279.90", "estoque": 6},
        {"id": "P009", "nome": "Óculos Black Diamond", "categoria": "Óculos", "descricao": "Óculos de design moderno e sofisticado.", "preco": "189.90", "estoque": 9},
    ]
    ids = {p.get("id") for p in produtos}
    for produto in iniciais:
        if produto["id"] not in ids:
            produtos.append(produto)
    salvar_json(ARQUIVO_PRODUTOS, produtos)
    if not ARQUIVO_CLIENTES.exists():
        salvar_json(ARQUIVO_CLIENTES, [])
    if not ARQUIVO_PEDIDOS.exists():
        salvar_json(ARQUIVO_PEDIDOS, [])
    return (produtos, ler_json(ARQUIVO_CLIENTES), ler_json(ARQUIVO_PEDIDOS))

def dinheiro(valor):
    return (
        f"R$ {float(valor):,.2f}"
        .replace(",", "X")
        .replace(".", ",")
        .replace("X", ".")
    )

def texto(valor, tamanho=14, cor=BRANCO, negrito=False, centralizado=False):
    return ft.Text(
        str(valor),
        size=tamanho,
        color=cor,
        weight=ft.FontWeight.BOLD if negrito else ft.FontWeight.NORMAL,
        text_align=ft.TextAlign.CENTER if centralizado else ft.TextAlign.LEFT
    )

def campo(rotulo):
    return ft.TextField(
        label=rotulo,
        border_color=DOURADO,
        color=BRANCO,
        cursor_color=DOURADO,
        label_style=ft.TextStyle(color=PRATA)
    )

def botao(rotulo, acao, destaque=False):
    return ft.Button(
        rotulo,
        on_click=acao,
        bgcolor=DOURADO if destaque else CARD_CLARO,
        color=PRETO if destaque else PRATA
    )

def painel(conteudo, largura=None):
    return ft.Container(
        content=conteudo,
        width=largura,
        bgcolor=CARD,
        padding=18,
        border_radius=14,
        border=ft.Border.all(1, "#4A4027")
    )

def main(page: ft.Page):

    page.title = "Lumi Store | Luxury Boutique"
    page.theme_mode = ft.ThemeMode.DARK
    page.bgcolor = PRETO
    page.padding = 20
    page.scroll = ft.ScrollMode.AUTO
    page.window_width = 1200
    page.window_height = 850
    page.window_min_width = 350
    page.window_min_height = 600
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.vertical_alignment = ft.MainAxisAlignment.START

    produtos, clientes, pedidos = preparar_banco()
    carrinho = []

    conteudo = ft.Column(spacing=18, expand=True, horizontal_alignment=ft.CrossAxisAlignment.CENTER)
    aviso = ft.Text(color=DOURADO, size=13, text_align=ft.TextAlign.CENTER)

    def notificar(mensagem, cor=DOURADO):
        aviso.value = mensagem
        aviso.color = cor
        page.update()

    def salvar_tudo():
        salvar_json(ARQUIVO_PRODUTOS, produtos)
        salvar_json(ARQUIVO_CLIENTES, clientes)
        salvar_json(ARQUIVO_PEDIDOS, pedidos)

    def abrir_pagina(titulo, descricao, componentes):
        conteudo.controls.clear()
        conteudo.controls.append(
            ft.Column(
                [
                    texto(titulo, 27, DOURADO, True, True),
                    texto(descricao, 13, PRATA, False, True)
                ],
                spacing=5,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER
            )
        )
        conteudo.controls.extend(componentes)
        page.update()

    def fechar_dialogo(dialogo):
        dialogo.open = False
        page.update()

    def menu():
        paginas = ["Início", "Produtos", "Carrinho", "Clientes", "Pedidos", "Gestão"]
        return ft.Row(
            [
                ft.Button(
                    nome,
                    on_click=lambda e, destino=nome: navegar(destino),
                    bgcolor=CARD_CLARO,
                    color=DOURADO if nome == "Início" else PRATA
                )
                for nome in paginas
            ],
            wrap=True,
            spacing=7,
            alignment=ft.MainAxisAlignment.CENTER
        )

    def navegar(destino):
        funcoes = {
            "Início": pagina_inicio,
            "Produtos": pagina_produtos,
            "Carrinho": pagina_carrinho,
            "Clientes": pagina_clientes,
            "Pedidos": pagina_pedidos,
            "Gestão": pagina_gestao
        }
        funcoes[destino]()

    def adicionar_carrinho(produto):
        if produto["estoque"] <= 0:
            notificar("Produto sem estoque disponível.", VERMELHO)
            return
        item = next((x for x in carrinho if x["produto_id"] == produto["id"]), None)
        if item:
            if item["quantidade"] >= produto["estoque"]:
                notificar("Quantidade maior que o estoque.", VERMELHO)
                return
            item["quantidade"] += 1
        else:
            carrinho.append({
                "produto_id": produto["id"],
                "nome": produto["nome"],
                "preco": float(produto["preco"]),
                "quantidade": 1
            })
        notificar("Produto adicionado ao carrinho!", VERDE)

    def card_produto(produto):
        return painel(
            ft.Column(
                [
                    ft.Container(
                        content=ft.Column(
                            [
                                texto("L U M I", 25, DOURADO, True, True),
                                texto(produto["categoria"].upper(), 10, PRATA, False, True)
                            ],
                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            alignment=ft.MainAxisAlignment.CENTER,
                            spacing=5
                        ),
                        height=90,
                        bgcolor="#292929",
                        border_radius=10,
                        alignment=ft.Alignment.CENTER
                    ),
                    texto(produto["nome"], 16, DOURADO, True, True),
                    texto(produto["descricao"], 12, CINZA, False, True),
                    texto(dinheiro(produto["preco"]), 19, BRANCO, True, True),
                    texto("Estoque: " + str(produto["estoque"]), 11, PRATA, False, True),
                    botao("Adicionar ao carrinho", lambda e, p=produto: adicionar_carrinho(p), True)
                ],
                spacing=9,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER
            ),
            largura=225
        )

    def pagina_produtos():
        busca = campo("Buscar produto")
        filtro = ft.Dropdown(
            label="Categoria",
            value="Todas",
            options=[ft.DropdownOption("Todas")] + [ft.DropdownOption(c) for c in CATEGORIAS],
            border_color=DOURADO,
            color=BRANCO,
            width=220
        )
        grade = ft.Row(wrap=True, spacing=12, run_spacing=12, alignment=ft.MainAxisAlignment.CENTER)

        def filtrar(e=None):
            grade.controls.clear()
            termo = (busca.value or "").lower()
            categoria = filtro.value
            encontrados = [p for p in produtos if termo in p["nome"].lower() and (categoria == "Todas" or p["categoria"] == categoria)]
            if encontrados:
                for produto in encontrados:
                    grade.controls.append(card_produto(produto))
            else:
                grade.controls.append(texto("Nenhum produto encontrado.", 15, PRATA, False, True))
            page.update()

        busca.on_change = filtrar
        filtro.on_change = filtrar
        filtrar()
        abrir_pagina(
            "Nossa coleção",
            "Descubra peças que combinam com sua personalidade.",
            [ft.Row([busca, filtro], wrap=True, spacing=10, alignment=ft.MainAxisAlignment.CENTER), grade, aviso]
        )

    def pagina_carrinho():
        lista = ft.Column(spacing=12, horizontal_alignment=ft.CrossAxisAlignment.CENTER)

        def atualizar_lista():
            lista.controls.clear()
            total = sum(item["preco"] * item["quantidade"] for item in carrinho)
            if not carrinho:
                lista.controls.append(texto("Seu carrinho está vazio.", 16, PRATA, False, True))
            for item in carrinho:
                subtotal = item["preco"] * item["quantidade"]
                lista.controls.append(
                    painel(
                        ft.Row(
                            [
                                ft.Column(
                                    [
                                        texto(item["nome"], 16, DOURADO, True),
                                        texto(dinheiro(item["preco"]), 13, PRATA),
                                        texto("Quantidade: " + str(item["quantidade"]), 13),
                                        texto("Subtotal: " + dinheiro(subtotal), 14, DOURADO)
                                    ],
                                    expand=True
                                ),
                                ft.Row(
                                    [
                                        ft.Button("-", on_click=lambda e, it=item: alterar(it, -1)),
                                        ft.Button("+", on_click=lambda e, it=item: alterar(it, 1)),
                                        ft.Button("Remover", on_click=lambda e, it=item: remover(it))
                                    ],
                                    wrap=True,
                                    alignment=ft.MainAxisAlignment.CENTER
                                )
                            ],
                            wrap=True,
                            alignment=ft.MainAxisAlignment.CENTER
                        ),
                        largura=600
                    )
                )
            lista.controls.append(texto("TOTAL: " + dinheiro(total), 24, DOURADO, True, True))
            lista.controls.append(botao("Finalizar compra", finalizar_compra, True))
            page.update()

        def alterar(item, quantidade):
            produto = next((p for p in produtos if p["id"] == item["produto_id"]), None)
            if produto is None:
                return
            nova = item["quantidade"] + quantidade
            if nova <= 0:
                carrinho.remove(item)
            elif nova <= produto["estoque"]:
                item["quantidade"] = nova
            else:
                notificar("Estoque insuficiente.", VERMELHO)
            atualizar_lista()

        def remover(item):
            carrinho.remove(item)
            atualizar_lista()

        def finalizar_compra(e=None):
            if not carrinho:
                notificar("Seu carrinho está vazio.", VERMELHO)
                return
            if not clientes:
                notificar("Cadastre um cliente antes da compra.", VERMELHO)
                return
            selecao = ft.Dropdown(
                label="Selecione o cliente",
                options=[ft.DropdownOption(c["nome"]) for c in clientes],
                border_color=DOURADO,
                color=BRANCO
            )
            pagamento = ft.Dropdown(
                label="Forma de pagamento",
                value="Pix",
                options=[ft.DropdownOption("Pix"), ft.DropdownOption("Cartão"), ft.DropdownOption("Dinheiro")],
                border_color=DOURADO,
                color=BRANCO
            )
            dialogo = ft.AlertDialog(
                modal=True,
                title=texto("Finalizar compra", 20, DOURADO, True, True),
                content=ft.Column([selecao, pagamento], tight=True, width=300, horizontal_alignment=ft.CrossAxisAlignment.CENTER),
                actions=[
                    ft.Button("Cancelar", on_click=lambda e: fechar_dialogo(dialogo)),
                    ft.Button("Confirmar pedido", bgcolor=DOURADO, color=PRETO, on_click=lambda e: confirmar(selecao, pagamento, dialogo))
                ],
                actions_alignment=ft.MainAxisAlignment.CENTER
            )
            page.open(dialogo)

        def confirmar(selecao, pagamento, dialogo):
            if selecao.value is None:
                notificar("Selecione um cliente.", VERMELHO)
                return
            for item in carrinho:
                produto = next((p for p in produtos if p["id"] == item["produto_id"]), None)
                if produto is None or produto["estoque"] < item["quantidade"]:
                    notificar("Estoque insuficiente para " + item["nome"], VERMELHO)
                    return
            cliente_nome = selecao.value
            cliente = next((c for c in clientes if c["nome"] == cliente_nome), None)
            total = sum(item["preco"] * item["quantidade"] for item in carrinho)
            pedido = {
                "id": gerar_id("PED"),
                "cliente": cliente["nome"],
                "telefone": cliente["telefone"],
                "data": datetime.now().strftime("%d/%m/%Y %H:%M"),
                "pagamento": pagamento.value,
                "itens": [item.copy() for item in carrinho],
                "total": round(total, 2)
            }
            for item in carrinho:
                produto = next(p for p in produtos if p["id"] == item["produto_id"])
                produto["estoque"] -= item["quantidade"]
            pedidos.append(pedido)
            carrinho.clear()
            salvar_tudo()
            fechar_dialogo(dialogo)
            notificar("Compra realizada com sucesso!", VERDE)
            pagina_carrinho()

        atualizar_lista()
        abrir_pagina("Meu carrinho", "Revise seus produtos antes de concluir a compra.", [lista, aviso])

    def pagina_clientes():
        nome_c = campo("Nome completo")
        telefone_c = campo("Telefone")
        email_c = campo("E-mail")
        endereco_c = campo("Endereço")
        lista = ft.Column(spacing=10, horizontal_alignment=ft.CrossAxisAlignment.CENTER)

        def atualizar_lista():
            lista.controls.clear()
            if not clientes:
                lista.controls.append(texto("Nenhum cliente cadastrado.", 15, PRATA, False, True))
            else:
                for i, c in enumerate(clientes):
                    lista.controls.append(
                        painel(
                            ft.Row(
                                [
                                    ft.Column(
                                        [
                                            texto(c["nome"], 16, DOURADO, True),
                                            texto(f'Tel: {c["telefone"]}', 13, PRATA),
                                            texto(f'Email: {c["email"]}', 13, PRATA),
                                            texto(f'End: {c["endereco"]}', 13, PRATA),
                                        ],
                                        expand=True
                                    ),
                                    ft.Button("Excluir", on_click=lambda e, idx=i: excluir_cliente(idx))
                                ],
                                wrap=True,
                                alignment=ft.MainAxisAlignment.CENTER
                            ),
                            largura=600
                        )
                    )
            page.update()

        def excluir_cliente(idx):
            clientes.pop(idx)
            salvar_tudo()
            atualizar_lista()
            notificar("Cliente excluído.", VERMELHO)

        def cadastrar_cliente(e):
            if not nome_c.value or not telefone_c.value:
                notificar("Preencha nome e telefone.", VERMELHO)
                return
            clientes.append({
                "id": gerar_id("CLI"),
                "nome": nome_c.value,
                "telefone": telefone_c.value,
                "email": email_c.value or "",
                "endereco": endereco_c.value or ""
            })
            salvar_tudo()
            nome_c.value = ""
            telefone_c.value = ""
            email_c.value = ""
            endereco_c.value = ""
            notificar("Cliente cadastrado com sucesso!", VERDE)
            atualizar_lista()

        atualizar_lista()
        abrir_pagina(
            "Clientes",
            "Cadastre seus clientes para finalizar as compras.",
            [
                painel(ft.Column([nome_c, telefone_c, email_c, endereco_c, botao("Cadastrar cliente", cadastrar_cliente, True), aviso], spacing=10, horizontal_alignment=ft.CrossAxisAlignment.CENTER), largura=600),
                lista
            ]
        )

    def pagina_pedidos():
        lista = ft.Column(spacing=12, horizontal_alignment=ft.CrossAxisAlignment.CENTER)
        if not pedidos:
            lista.controls.append(texto("Nenhum pedido ainda.", 16, PRATA, False, True))
        else:
            for p in pedidos:
                itens_txt = "\n".join([f'{it["nome"]} x{it["quantidade"]} - {dinheiro(it["preco"] * it["quantidade"])}' for it in p["itens"]])
                lista.controls.append(
                    painel(
                        ft.Column(
                            [
                                texto(f'Pedido {p["id"]} - {p["data"]}', 16, DOURADO, True, True),
                                texto(f'Cliente: {p["cliente"]} - {p["telefone"]}', 13, BRANCO, False, True),
                                texto(f'Pagamento: {p["pagamento"]}', 13, PRATA, False, True),
                                texto(itens_txt, 13, CINZA, False, True),
                                texto("Total: " + dinheiro(p["total"]), 18, DOURADO, True, True),
                            ],
                            spacing=5,
                            horizontal_alignment=ft.CrossAxisAlignment.CENTER
                        ),
                        largura=600
                    )
                )
        abrir_pagina("Pedidos", "Histórico de vendas da Lumi Store.", [lista])

    def pagina_gestao():
        nome_p = campo("Nome do produto")
        desc_p = campo("Descrição")
        preco_p = campo("Preço - ex: 149.90")
        estoque_p = campo("Estoque")
        cat_p = ft.Dropdown(
            label="Categoria",
            options=[ft.DropdownOption(c) for c in CATEGORIAS],
            border_color=DOURADO,
            color=BRANCO,
            width=220
        )
        cat_p.value = CATEGORIAS[0]
        indice_edicao = {"valor": None}
        lista = ft.Column(spacing=10, horizontal_alignment=ft.CrossAxisAlignment.CENTER)

        def atualizar_lista():
            lista.controls.clear()
            for i, p in enumerate(produtos):
                lista.controls.append(
                    painel(
                        ft.Row(
                            [
                                ft.Column(
                                    [texto(p["nome"], 16, DOURADO, True), texto(f'{p["categoria"]} - {dinheiro(p["preco"])} - Estoque: {p["estoque"]}', 13, PRATA)],
                                    expand=True
                                ),
                                ft.Row(
                                    [
                                        ft.Button("Editar", on_click=lambda e, idx=i: editar_prod(idx)),
                                        ft.Button("Excluir", on_click=lambda e, idx=i: excluir_prod(idx)),
                                    ],
                                    alignment=ft.MainAxisAlignment.CENTER
                                )
                            ],
                            wrap=True,
                            alignment=ft.MainAxisAlignment.CENTER
                        ),
                        largura=600
                    )
                )
            page.update()

        def editar_prod(idx):
            p = produtos[idx]
            indice_edicao["valor"] = idx
            nome_p.value = p["nome"]
            desc_p.value = p["descricao"]
            preco_p.value = str(p["preco"])
            estoque_p.value = str(p["estoque"])
            cat_p.value = p["categoria"]
            notificar(f'Editando: {p["nome"]}')
            page.update()

        def excluir_prod(idx):
            produtos.pop(idx)
            salvar_tudo()
            atualizar_lista()
            notificar("Produto excluído.", VERMELHO)

        def salvar_prod(e):
            if not nome_p.value or not preco_p.value or not estoque_p.value:
                notificar("Preencha nome, preço e estoque.", VERMELHO)
                return
            try:
                valor = float(str(preco_p.value).replace(",", "."))
                qtd = int(estoque_p.value)
            except:
                notificar("Confira preço e estoque.", VERMELHO)
                return
            novo = {
                "id": produtos[indice_edicao["valor"]]["id"] if indice_edicao["valor"] is not None else gerar_id("P"),
                "nome": nome_p.value,
                "categoria": cat_p.value,
                "descricao": desc_p.value or "",
                "preco": f"{valor:.2f}",
                "estoque": qtd
            }
            if indice_edicao["valor"] is None:
                produtos.append(novo)
                notificar("Produto cadastrado!", VERDE)
            else:
                produtos[indice_edicao["valor"]] = novo
                indice_edicao["valor"] = None
                notificar("Produto atualizado!", VERDE)
            nome_p.value = ""
            desc_p.value = ""
            preco_p.value = ""
            estoque_p.value = ""
            salvar_tudo()
            atualizar_lista()

        atualizar_lista()
        abrir_pagina(
            "Gestão de Produtos",
            "Cadastre, edite e exclua produtos da loja.",
            [
                painel(ft.Column([nome_p, cat_p, desc_p, preco_p, estoque_p, botao("Salvar produto", salvar_prod, True), aviso], spacing=10, horizontal_alignment=ft.CrossAxisAlignment.CENTER), largura=600),
                lista
            ]
        )

    def pagina_inicio():
        total_vendas = sum(p["total"] for p in pedidos)
        abrir_pagina(
            "LUMI STORE",
            "Elegância em cada detalhe.",
            [
                painel(
                    ft.Column(
                        [
                            texto("Bem-vindo à Lumi Store!", 24, DOURADO, True, True),
                            texto("Descubra acessórios que combinam com você.", 14, BRANCO, False, True),
                            texto(f'Produtos: {len(produtos)}  |  Clientes: {len(clientes)}  |  Pedidos: {len(pedidos)}  |  Total vendido: {dinheiro(total_vendas)}', 13, PRATA, False, True),
                            ft.Row(
                                [
                                    botao("Ver Produtos", lambda e: navegar("Produtos"), True),
                                    botao("Ver Carrinho", lambda e: navegar("Carrinho")),
                                    botao("Gerenciar", lambda e: navegar("Gestão")),
                                ],
                                wrap=True,
                                alignment=ft.MainAxisAlignment.CENTER
                            )
                        ],
                        spacing=12,
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER
                    ),
                    largura=700
                ),
                aviso
            ]
        )

    page.add(
        ft.Column(
            [
                texto("LUMI STORE", 32, DOURADO, True, True),
                texto("Elegância em cada detalhe.", 14, PRATA, False, True),
                menu(),
                conteudo
            ],
            spacing=15,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            alignment=ft.MainAxisAlignment.START
        )
    )

    pagina_inicio()

ft.run(main)