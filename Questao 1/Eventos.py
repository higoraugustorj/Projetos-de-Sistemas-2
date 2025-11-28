def registrar_evento(nome_evento, local, data, *participantes, **detalhes_adicionais):
    print("Nome Evento: ", nome_evento)
    print("Local: ", local)
    print("Data: ", data)
    print("\nParticipantes:")

    for participante in participantes:
        print("",participante)

    print("\nInformações Extras:")
    for k,v in detalhes_adicionais.items():
        print(k,": ", v)

info_basicas = ("Conferência Tech", "Centro de Convenções", "25/11/2025")
lista_participantes = ["Alice", "Bob", "Carlos"]
extras_evento = {"horário": "09:00", "organizador": "Empresa X", "patrocinador": "Global Corp"}

registrar_evento(*info_basicas, *lista_participantes, "diana", **extras_evento)