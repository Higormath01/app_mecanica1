import flet as ft
from flet import AppBar, Text, View
from flet.core.colors import Colors


#API_URL = "http://10.135.235.62:5000"


def main(page: ft.Page):
    page.title = "Cadastro"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.window.width = 375
    page.window.height = 667

    clientes, veiculos, ordens = [], [], []

    def input_field(label):
        return ft.TextField(
            label=label,
            border_radius=10,
            filled=True,
            fill_color=Colors.BLUE_50,
            border_color=Colors.BLUE_300
        )

    input_nome = input_field("Nome:")
    input_cpf = input_field("CPF:")
    input_telefone = input_field("Telefone:")
    input_endereco = input_field("Endereço:")

    input_marca = input_field("Marca:")
    input_modelo = input_field("Modelo:")
    input_placa = input_field("Placa:")
    input_ano_fabricacao = input_field("Ano de fabricação:")
    input_id = input_field("Id:")

    input_data_abertura = input_field("Data da abertura:")
    input_descricao_servico = input_field("Descrição do serviço:")
    input_status = input_field("Status:")
    input_valor_estimado = input_field("Valor estimado:")
    input_id = input_field("ID:")

    def cadastrar_cliente(e):
        page.go("/cliente")

    def cadastrar_veiculo(e):
        page.go("/veiculo")

    def cadastrar_ordem(e):
        page.go("/ordem")

    def ver_cadastrados(e):
        page.go("/cadastrados")

    def ver_ordems(e):
        page.go("/ordems")

    def ver_veiculos(e):
        page.go("/veiculos")

    def voltar(e):
        page.go("/")

    def salvar_cliente(e):
        if input_nome.value and input_cpf.value and input_telefone.value and input_endereco.value:
            clientes.append({
                "nome": input_nome.value,
                "cpf": input_cpf.value,

                "telefone": input_telefone.value,
                "endereco": input_endereco.value
            })
            input_nome.value = input_cpf.value = input_telefone.value = input_endereco.value = ""
            page.go("/cadastrados")

    def salvar_veiculo(e):
        if input_marca.value and input_modelo.value and input_placa.value and input_ano_fabricacao.value and input_id.value:
            veiculos.append({
                "marca": input_marca.value,
                "modelo": input_modelo.value,
                "placa": input_placa.value,
                "ano_fabricacao": input_ano_fabricacao.value,
                "id": input_id.value,
            })
            input_marca.value = input_modelo.value = input_placa.value = input_id.value =input_ano_fabricacao.value = ""
            page.go("/veiculos")

    def salvar_ordem(e):
        if input_data_abertura.value and input_descricao_servico.value and input_status.value and input_valor_estimado.value and input_id.value:
            ordens.append({
                "data_abertura": input_data_abertura.value,
                "descricao_servico": input_descricao_servico.value,
                "status": input_status.value,
                "valor_estimado": input_valor_estimado.value,
                "id": input_id.value,
            })
            input_data_abertura.value = input_descricao_servico.value = input_status.value = input_id.value=  input_valor_estimado.value = ""
            page.go("/ordems")

    # Botões do Inicio
    def main_view():
        return ft.Column(
            controls=[
                ft.Image(src="imagem.png", width=350),
                ft.ElevatedButton("Cadastrar Cliente", on_click=cadastrar_cliente, bgcolor=Colors.BLUE_700,
                                  color=Colors.WHITE),
                ft.ElevatedButton("Cadastrar Veículo", on_click=cadastrar_veiculo, bgcolor=Colors.BLUE_700,
                                  color=Colors.WHITE),
                ft.ElevatedButton("Cadastrar Ordem de Serviço", on_click=cadastrar_ordem, bgcolor=Colors.BLUE_700,
                                  color=Colors.WHITE),
                ft.ElevatedButton("Ver Cadastrados", on_click=ver_cadastrados, bgcolor=Colors.WHITE,
                                  color=Colors.BLUE_700),
                ft.ElevatedButton("Ver Ordens de Serviço", on_click=ver_ordems, bgcolor=Colors.WHITE,
                                  color=Colors.BLUE_700),
                ft.ElevatedButton("Ver veiculos", on_click=ver_veiculos, bgcolor=Colors.WHITE, color=Colors.BLUE_700),
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=10,
        )

    # botões salvar e voltar
    def form_view(title, inputs, on_save):
        return ft.View(
            f"/{title.lower()}",
            controls=[
                *[ft.Container(content=i, padding=5) for i in inputs],
                ft.Container(ft.ElevatedButton("Salvar", on_click=on_save, expand=True), padding=5),
                ft.Container(ft.ElevatedButton("Voltar", on_click=voltar, expand=True), padding=5),
            ],
            appbar=AppBar(title=Text(f"Cadastrar {title}"), bgcolor=Colors.BLUE_800),
            bgcolor=Colors.BLUE_50

        )

    def main_view():
        return ft.Column(
            controls=[
                ft.Image(src="imagem.png", width=350),
                ft.ElevatedButton("Cadastrar Cliente", on_click=cadastrar_cliente, bgcolor=Colors.BLUE_700,
                                  color=Colors.WHITE,),
                ft.ElevatedButton("Cadastrar Veículo", on_click=cadastrar_veiculo, bgcolor=Colors.BLUE_700,
                                  color=Colors.WHITE),
                ft.ElevatedButton("Cadastrar Ordem de Serviço", on_click=cadastrar_ordem, bgcolor=Colors.BLUE_700,
                                  color=Colors.WHITE),
                ft.ElevatedButton("Ver Cadastrados", on_click=ver_cadastrados, bgcolor=Colors.WHITE,
                                  color=Colors.BLUE_700),
                ft.ElevatedButton("Ver Ordens de serviço", on_click=ver_ordems, bgcolor=Colors.WHITE,
                                  color=Colors.BLUE_700),
                ft.ElevatedButton("Ver Veiculos", on_click=ver_veiculos , bgcolor=Colors.WHITE
                                  , color=Colors.BLUE_700),
            ],
            
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=10,
        )

    # definições
    def cliente_view():
        return form_view("Cliente", [input_nome, input_cpf, input_telefone, input_endereco], salvar_cliente)

    def veiculo_view():
        return form_view("Veículo", [input_marca, input_modelo, input_placa, input_ano_fabricacao,input_id], salvar_veiculo)

    def ordem_view():
        return form_view("Ordem de Serviço",
                         [input_data_abertura, input_descricao_servico, input_status, input_valor_estimado,input_id],
                         salvar_ordem)

    def cadastrados_view():
        return ft.View(
            "/cadastrados",
            controls=[
                *[ft.Text(f" NOME: {c['nome']}  \n"
                          f"CPF: {c['cpf']} \n "
                          f"TELEFONE: {c['telefone']} \n "
                          f"ENDEREÇO: {c['endereco']}") for c in clientes],
                ft.ElevatedButton("Voltar", on_click=voltar),
                ft.Divider(),

            ],
            appbar=AppBar(title=Text("Cadastrados"), bgcolor=Colors.BLUE_800),
            bgcolor=Colors.BLUE_50
        )

    def Ordems_view():
        return ft.View(
            "/ordems",
            controls=[
                *[ft.Text(f"DATA DE ABERTURA: {o['data_abertura']}  \n"
                          f"DESCRIÇÃO DO SEVIÇO: {o['descricao_servico']}  \n"
                          f"STATUS: {o['status']}\n"
                          f"VALOR ESTIMADO:  R$ {o['valor_estimado']}") for o in ordens],
                ft.ElevatedButton("Voltar", on_click=voltar),
            ],
            appbar=AppBar(title=Text("Ordens de serviço"), bgcolor=Colors.BLUE_800),
            bgcolor=Colors.BLUE_50
        )


    def veiculos_view():
        return ft.View(
            "/veiculos",
            controls=[

                *[ft.Text(f"MARCA: {v['marca']} \n"
                          f"MODELO: {v['modelo']}\n"
                          f"PLACA: {v['placa']}\n"
                          f"ANO DE FABRICAÇÃO: {v['ano_fabricacao']}") for v in veiculos],
                ft.ElevatedButton("Voltar", on_click=voltar),
                ft.Divider(),

            ],
            appbar=AppBar(title=Text("veiculos"), bgcolor=Colors.BLUE_800),
            bgcolor=Colors.BLUE_50
        )

    def gerencia_rotas(route):
        page.views.clear()
        if page.route == "/":
            page.views.append(View("/", [main_view()], bgcolor=Colors.BLUE_50))
        elif page.route == "/cliente":
            page.views.append(cliente_view())
        elif page.route == "/veiculo":
            page.views.append(veiculo_view())
        elif page.route == "/ordem":
            page.views.append(ordem_view())
        elif page.route == "/cadastrados":
            page.views.append(cadastrados_view())
        elif page.route == "/ordems":
            page.views.append(Ordems_view())
        elif page.route == "/veiculos":
            page.views.append(veiculos_view())
        page.update()

    page.on_route_change = gerencia_rotas
    page.go("/")


ft.app(target=main)
