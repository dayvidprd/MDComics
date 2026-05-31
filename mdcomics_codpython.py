import mysql.connector
from datetime import date
import time

# REALIZANDO A CONEXÃO COM O BANCO DE DADOS

conexao = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="mdcomics"
)

cursor = conexao.cursor()

print("MDC / COMICS")
print("Bem vindos ao nosso sistema de Streaming!")
time.sleep(0.3)
print("Para acessar nosso serviço, é necessário criar uma conta ou fazer login.")
time.sleep(0.6)
print(" ")

while True:

    print("1 - Criar conta")
    time.sleep(0.1)
    print("2 - Login")
    time.sleep(0.2)
    print("3 - Sair do programa")
    time.sleep(0.3)
    print(" ")
    op = input("Opção: ")

    # Pela escolha do usuário ele vai começar a fazer a criação da conta

    if op == "1":

        print("Iniciando criação de conta. Prossiga com as suas informações nos campos abaixo:")
        time.sleep(0.4)
        # usu_NOME - Inserção do nome para armazenar no banco de dados

        while True:

            nome = input("Insira seu nome completo: ")

            if len(nome) >=3:
                break

            print("Nome muito curto!")

        #uso_SENHA

        while True:

            senha = input("Crie sua senha: ")

            if len(senha) >=4:
                break

            print("Senha muito curta!")

        #uso_EMAIL

        while True:

            email = input("Digite um E-mail válido: ")

            if "@" not in email or "." not in email:

                print("Email inválido!")
                continue

            # Verificando se o email já está exsitindo no banco de dados. Caso esteja, vamos utilizar o break junto do print para dar invalido, para que o usuario escolha outra email diferente do que foi psoto.

            sql = f"""
SELECT usu_email
FROM tb_usuario
WHERE usu_email = '{email}'
"""

            cursor.execute(sql)

            email_existente = cursor.fetchone()

            if email_existente:

                print("Esse email já está cadastrado! Tente outro.")

            else:

                break

        #uso_data_nascimento - aqui o usuario vai inserir a data dele, caso ele coloque no formato diferentes do que pedimos vai estar errado, e tambem fizemos a verificacao caso o usuario escolha o dia e mes maior que 31(dia) ou 12(mes) ou menor que 1(dia) e menor que 1(mes) e tambem colocamos um ano para controlar a data. onde no nosso sistema apenas pode ser posto o ano até 1900. caso seja abaixo disso, vai dar erro.

        while True:
        
            nascimento = input("Data de nascimento (DiaMêsAno):")
        
            if (nascimento.isdigit() and
                len(nascimento) == 8):
        
                dia = int(nascimento[0:2])
                mes = int(nascimento[2:4])
                ano = int(nascimento[4:8])
        
                if (dia >= 1 and dia <= 31 and
                    mes >= 1 and mes <= 12 and
                    ano >= 1900):
        
                    nascimento_mysql =(
                        str(ano) + "-" +
                        str(mes) + "-" +
                        str(dia))
        
                    break

            print("Data inválida!")

        # pag_banco BANCO - Vai ser possível o usuário escolher em uma das opcções pré selecionadas por nós, qual o banco que ele vai utilizar.
        
        while True:
            print("Opções bancárias pré-selecionadas:")

            print("1 - Nubank")
            time.sleep(0.1)
            print("2 - Itaú")
            time.sleep(0.2)
            print("3 - Caixa")
            time.sleep(0.3)
            print("4 - Bradesco")
            time.sleep(0.4)
            print("5 - Outros")
            time.sleep(0.5)
            print(" ")
            banco = input("Digite o número de acordo com o seu Banco: ")

            if banco == "1":
                banco_nome = "Nubank"
                break

            elif banco == "2":
                banco_nome = "Itaú"
                break

            elif banco == "3":
                banco_nome = "Caixa"
                break

            elif banco == "4":
                banco_nome = "Bradesco"
                break

            elif banco == "5":
                banco_nome = "Outros"
                break
            else:
                print("Escolha inválida, digite um dos números informados abaixo!")
            
        print(" ")
        
        #pag_formapagamento PAGAMENTO - Aqui vamos colocar a forma de pagamento que o usuário pode selecionar.
        while True:
            print("Qual será a forma de pagamento?")
            time.sleep(0.1)
            print("1 - Cartão de Crédito")
            time.sleep(0.2)
            print("2 - Cartão de Débito")
            time.sleep(0.3)
            print("3 - Pix")
            time.sleep(0.4)
            print(" ")
            pagamento = input("Forma de pagamento: ")

            if pagamento == "1":
                forma = "Crédito"
                break

            elif pagamento == "2":
                forma = "Débito"
                break
                
            elif pagamento == "3":
                forma = "Pix"
                break
        
            else:
                print("Forma de pagamento inválida!")
                time.sleep(0.5)
            
        # Descrição sobre os planos ofertados (MENSAL BÁSICO E MENSAL PREMIUM)
        
        print(" ")
        print("Abaixo estão listadas as descrições dos nossos planos:")

        print("1 - Mensal Básico  R$29,90")
        time.sleep(0.1)
        print("Acesso há um único estúdio(Marvel ou DC)")
        time.sleep(0.2)
        print("Resolução Full HD (1080p) sem HDR")
        time.sleep(0.3)
        print("Compartilhamento com até 2 usuários")
        time.sleep(0.4)
        print(" ")
        print("2 - Mensal Premium  R$59,90")
        time.sleep(0.10)
        print("Acesso a TODOS os estúdios")
        time.sleep(0.11)
        print("Resolução Quad HD (1440p) HDR Plus")
        time.sleep(0.12)
        print("Compartilhamento com até 5 usuários")
        time.sleep(0.13)

        while True:
            print(" ")
            plano = input("Escolha qual plano você deseja usar: ")
            time.sleep(0.14)

            # PLANO MENSAL - dando a opção de escolha de acordo com o PLANO ESCOLHIDO(MENSAL BÁSICO), possibilitando o acesso à apenas um banco.

            if plano == "1":

                plano_id = 1

                print("Escolha o estúdio desejado:")
                time.sleep(0.1)
                print("1 - Marvel")
                time.sleep(0.2)
                print("2 - DC")
                time.sleep(0.3)

                while True:
                    
                    estudio = input("Estúdio: ")
                    time.sleep(0.5)
                    print(" ")

                    if estudio == "1":

                        estudio_id = 1
                        break

                    elif estudio == "2":

                        estudio_id = 2
                        break

                    else:

                        print("Escolha inválida!")

                break

            # PLANO PREMIUM - indicando ao usuário que escolheu o PLANO  PREMIUM  q ele tem acesso aos dois planos.

            elif plano == "2":

                plano_id = 2

                estudio_id = 3

                print("Plano Premium ativado!")
                time.sleep(0.2)
                print("Acesso liberado para Marvel e DC.")
                time.sleep(0.3)

                break

            else:

                print("Escolha inválida!")

        # INSERT USUÁRIO

        sql = f"""
INSERT INTO tb_usuario(
usu_nome,
usu_email,
usu_senha,
usu_data_nascimento,
usu_estuid)
VALUES
('{nome}','{email}','{senha}','{nascimento_mysql}',{estudio_id})
"""

        cursor.execute(sql)

        conexao.commit()

        usuario_id = cursor.lastrowid

        # INSERT PAGAMENTO

        sql = f"""
INSERT INTO tb_pagamento
(pag_formapagamento,pag_banco)
VALUES
('{forma}','{banco_nome}')
"""

        cursor.execute(sql)

        conexao.commit()

        pagamento_id = cursor.lastrowid # PEGA O ID DO ULTIMO REGISTRO (nome do usuario, chaves entrangeiras que ele está usando.)

        # INSERT ASSINATURA

        sql = f"""
INSERT INTO tb_assinatura
(assi_data,assi_usuid,assi_planid,assi_formapagamentoid)
VALUES
('{date.today()}',{usuario_id},{plano_id},{pagamento_id})
"""

        cursor.execute(sql)

        conexao.commit()
        print("Criando conta...")
        time.sleep(2)
        print("Conta criada com sucesso. Aproveite nosso serviço!")
        time.sleep(0.1)
        print(" ")
    
    # Realizando LOGIN
    

    elif op == "2":
        print(" ")
        print("Realize seu Login!")
        time.sleep(1)
        print(" ")
        email = input("Digite seu E-mail: ")
        time.sleep(0.2)
        senha = input("Insira sua Senha: ")
        time.sleep(0.3)
        sql = f"""
SELECT
tb_usuario.usu_id,
tb_usuario.usu_nome,
tb_usuario.usu_email,
tb_usuario.usu_data_nascimento,
tb_estudio.estu_nome,
tb_pagamento.pag_banco,
tb_pagamento.pag_formapagamento,
tb_plano.plan_nome,
tb_plano.plan_valor

FROM tb_usuario
INNER JOIN tb_estudio
ON tb_usuario.usu_estuid = tb_estudio.estu_id

INNER JOIN tb_assinatura
ON tb_usuario.usu_id = tb_assinatura.assi_usuid

INNER JOIN tb_pagamento
ON tb_assinatura.assi_formapagamentoid = tb_pagamento.pag_id

INNER JOIN tb_plano
ON tb_assinatura.assi_planid = tb_plano.plan_id

WHERE tb_usuario.usu_email = '{email}'
AND tb_usuario.usu_senha = '{senha}'
"""

        cursor.execute(sql)

        usuario = cursor.fetchone()

        if usuario:

            print("Login realziado com sucesso!")
            time.sleep(0.1)
            print(" ")
            
            print("Seja bem-vindo ao Universo da MDC COMICS - ", usuario[1])
            print("Abaixo estão listadas as suas informações:")
            
            print(" ")
            
            print("Nome:", usuario[1])
            time.sleep(0.1)
            print("Email:", usuario[2])
            time.sleep(0.1)
            print("Nascimento:", usuario[3])
            time.sleep(0.1)
            print("Estúdio:", usuario[4])
            time.sleep(0.1)
            print("Banco:", usuario[5])
            time.sleep(0.1)
            print("Pagamento:", usuario[6])
            time.sleep(0.1)
            print("Plano:", usuario[7])
            time.sleep(0.1)
            print("Valor:", usuario[8])
            time.sleep(0.1)
            
            print(" ")
            print("Qual das seguintes opções abaixo você deseja acessar?")
            time.sleep(0.1)
            
            print("1 - Editar dados da conta")
            time.sleep(0.3)
            print("2 - Deletar conta")
            time.sleep(0.4)
            print("3 - Sair da conta")
            time.sleep(0.5)
            
            escolha = input("Escolha: ")
            time.sleep(0.6)

            
            # EDITAR - opção para usuário editar seus dados que estão cadastrados no banco de dados.

            if escolha == "1":

                print("1- Nome")
                time.sleep(0.1)
                print("2 - Senha")
                time.sleep(0.2)
                print("3 - Email")
                time.sleep(0.3)

                editar = input("Campo: ")

                # editando nome

                if editar == "1":

                    novo = input("Novo nome: ")

                    sql = f"""
UPDATE tb_usuario
SET usu_nome = '{novo}'
WHERE usu_id = {usuario[0]}
"""

                    cursor.execute(sql)

                    conexao.commit()

                    print("Nome atualizado!")

                # editando senha

                elif editar == "2":

                    novo = input("Nova senha: ")

                    sql = f"""
UPDATE tb_usuario
SET usu_senha = '{novo}'
WHERE usu_id = {usuario[0]}
"""

                    cursor.execute(sql)

                    conexao.commit()

                    print("Senha atualizada!")

                # editando email

                elif editar == "3":

                    while True:

                        novo = input("Novo email: ")

                        if "@" not in novo or "." not in novo:

                            print("Email inválido!")
                            continue

                        sql = f"""
SELECT usu_email
FROM tb_usuario
WHERE usu_email = '{novo}'
                        """

                        cursor.execute(sql)

                        email_existente = cursor.fetchone()

                        if email_existente:

                            print("Esse email já existe!")

                        else:

                            break

                    sql = f"""
 UPDATE tb_usuario
SET usu_email = '{novo}'
WHERE usu_id = {usuario[0]}
"""

                    cursor.execute(sql)

                    conexao.commit()

                    print("Email atualizado!")

            # DANDO A OPÇÃO DO USUÁRIO DELETAR A PRÓPRIA CONTA

            elif escolha == "2":

                confirma = input("Deseja deletar sua conta? (s/n):")

                if confirma.lower() == "s":

                    sql = f"""
DELETE FROM tb_assinatura
WHERE assi_usuid = {usuario[0]}
"""

                    cursor.execute(sql)

                    sql = f"""
DELETE FROM tb_usuario
WHERE usu_id = {usuario[0]}
"""

                    cursor.execute(sql)

                    conexao.commit()

                    print("Conta deletada!")

            elif escolha == "3":

                print("Saindo...")
                time.sleep(1)

        else:

            print("Login inválido!")


    elif op == "3":
        # Caso o usuário escollha a opção 3, vamos "sair da conta dele e voltar para a tela de menu!"

        print("Encerrando sistema...")
        break

    else:

        print("Escolha apenas 1, 2 ou 3!")
cursor.close()
conexao.close()
