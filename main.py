# --- STEP 1: EXTRACT (Extração) ---
# Simulando a extração de dados de usuários de uma lista (ou CSV/API)
users = [
    {"id": 1, "nome": "Salomão", "notificacao": ""},
    {"id": 2, "nome": "Ana", "notificacao": ""},
    {"id": 3, "nome": "Carlos", "notificacao": ""}
]
print("Dados extraídos com sucesso.")

# --- STEP 2: TRANSFORM (Transformação) ---
# Aplicando uma regra de negócio: Gerar uma mensagem personalizada para cada um
def generate_news(user):
    return f"Olá {user['nome']}, acompanhe as novas tendências de TI e IA para 2026!"

for user in users:
    user['notificacao'] = generate_news(user)

print("Transformação concluída.")

# --- STEP 3: LOAD (Carregamento) ---
# No mundo real, salvaríamos em um Banco de Dados ou CSV. Aqui, vamos exibir o resultado.
print("\n--- Resultado do Pipeline de ETL ---")
for user in users:
    print(f"ID: {user['id']} | Nome: {user['nome']} | Mensagem: {user['notificacao']}")
