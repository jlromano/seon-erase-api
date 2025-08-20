# SEON Erase API - Teste de Deleção GDPR

Script para testar a API de Erase do SEON para conformidade com GDPR, permitindo a deleção de dados de usuários.

## 🚀 Como Usar

### 1. Configurar Credenciais

Defina a variável de ambiente com sua API Key do SEON:

```bash
export SEON_API_KEY='sua_chave_api_aqui'
```

Ou crie um arquivo `.env` baseado no `.env.example`:

```bash
cp .env.example .env
# Edite o arquivo .env com suas credenciais
```

### 2. Instalar Dependências

```bash
pip install requests python-dotenv
```

### 3. Executar o Script

```bash
python seon_erase_test.py
```

## 📝 O que o Script Faz

O script realiza dois testes:

1. **Teste 1**: Deleta emails sem especificar range de data (processa todos os registros)
2. **Teste 2**: Deleta emails com range de data (últimos 7 dias)

### Emails de Teste

Por padrão, o script tenta deletar:
- `test_gdpr_1@example.com`
- `test_gdpr_2@example.com`

Você pode modificar estes emails diretamente no script na variável `TEST_EMAILS`.

## ⚠️ Informações Importantes

- **Tempo de Processamento**: A deleção pode levar até 2 dias para ser concluída
- **Request ID**: Guarde o `request_id` retornado para rastrear o status da deleção
- **Limite de Data**: O range de datas não pode exceder 7 dias
- **Autenticação**: Verifique o método correto de autenticação na documentação do SEON (o script usa `X-API-KEY` no header)

## 🔧 Customização

### Modificar Domínios

No script, ajuste a variável `DOMAINS`:

```python
DOMAINS = ["verifymyage.com", "verifymyage.co.uk"]
```

### Deletar por Transaction IDs

Use o método `delete_by_transaction_ids`:

```python
result = client.delete_by_transaction_ids(
    domains=DOMAINS,
    transaction_ids=["txn_123", "txn_456"]
)
```

## 📊 Estrutura da Resposta

A API retorna um JSON com:

```json
{
    "request_id": "unique_identifier_for_tracking"
}
```

Use este ID para verificar o status da deleção com o suporte do SEON.

## 🛠 Troubleshooting

- **401 Unauthorized**: Verifique sua API Key
- **400 Bad Request**: Verifique os parâmetros enviados (domínios, emails, datas)
- **Timeout**: A API pode demorar para processar grandes volumes