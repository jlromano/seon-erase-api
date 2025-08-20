#!/usr/bin/env python3
"""
SEON Erase API Test Script
Testa a deleção de dados de usuários via API do SEON para conformidade com GDPR
"""

import requests
import json
from datetime import datetime, timedelta
import os
from typing import List, Dict, Optional
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class SEONEraseAPI:
    """Cliente para interação com a API de Erase do SEON"""
    
    def __init__(self, base_url: str, api_key: str):
        """
        Inicializa o cliente da API de Erase
        
        Args:
            base_url: URL base do SEON (ex: https://api.seon.io)
            api_key: Chave de API do SEON
        """
        self.base_url = base_url.rstrip('/')
        self.api_key = api_key
        self.endpoint = f"{self.base_url}/SeonRestService/erase-api/v2"
        
    def delete_by_emails(
        self,
        domains: List[str],
        emails: List[str],
        start_date: Optional[datetime] = None,
        end_date: Optional[datetime] = None
    ) -> Dict:
        """
        Deleta dados de usuários baseado em emails
        
        Args:
            domains: Lista de domínios a processar
            emails: Lista de emails para deletar
            start_date: Data inicial do range (opcional)
            end_date: Data final do range (opcional)
            
        Returns:
            Resposta da API com request_id para tracking
        """
        # Preparar o payload
        payload = {
            "domains": domains,
            "emails": emails
        }
        
        # Adicionar range de datas se fornecido
        if start_date and end_date:
            # Validar que o range não excede 7 dias
            if (end_date - start_date).days > 7:
                raise ValueError("O range de datas não pode exceder 7 dias")
            
            # Use simpler ISO format without microseconds
            payload["start"] = start_date.strftime("%Y-%m-%dT%H:%M:%S")
            payload["end"] = end_date.strftime("%Y-%m-%dT%H:%M:%S")
        
        # Headers da requisição
        headers = {
            "Content-Type": "application/json",
            "X-API-KEY": self.api_key  # Ajustar conforme documentação real
        }
        
        print(f"\n📤 Enviando requisição para: {self.endpoint}")
        print(f"📋 Payload:")
        print(json.dumps(payload, indent=2))
        
        try:
            # Fazer a requisição
            response = requests.post(
                self.endpoint,
                json=payload,
                headers=headers,
                timeout=30
            )
            
            # Log da resposta
            print(f"\n📥 Status Code: {response.status_code}")
            
            if response.status_code in [200, 201]:  # 201 Created is also success
                result = response.json()
                data = result.get('data', {})
                request_id = data.get('request_id', 'N/A')
                print(f"✅ Sucesso! Request ID: {request_id}")
                return result
            else:
                print(f"❌ Erro na requisição:")
                print(f"Response: {response.text}")
                response.raise_for_status()
                
        except requests.exceptions.RequestException as e:
            print(f"❌ Erro ao fazer requisição: {str(e)}")
            raise
    
    def delete_by_transaction_ids(
        self,
        domains: List[str],
        transaction_ids: List[str]
    ) -> Dict:
        """
        Deleta dados baseado em IDs de transação
        
        Args:
            domains: Lista de domínios a processar
            transaction_ids: Lista de IDs de transação para deletar
            
        Returns:
            Resposta da API com request_id para tracking
        """
        payload = {
            "domains": domains,
            "transaction_ids": transaction_ids
        }
        
        headers = {
            "Content-Type": "application/json",
            "X-API-KEY": self.api_key
        }
        
        print(f"\n📤 Enviando requisição para: {self.endpoint}")
        print(f"📋 Payload:")
        print(json.dumps(payload, indent=2))
        
        try:
            response = requests.post(
                self.endpoint,
                json=payload,
                headers=headers,
                timeout=30
            )
            
            print(f"\n📥 Status Code: {response.status_code}")
            
            if response.status_code in [200, 201]:  # 201 Created is also success
                result = response.json()
                data = result.get('data', {})
                request_id = data.get('request_id', 'N/A')
                print(f"✅ Sucesso! Request ID: {request_id}")
                return result
            else:
                print(f"❌ Erro na requisição:")
                print(f"Response: {response.text}")
                response.raise_for_status()
                
        except requests.exceptions.RequestException as e:
            print(f"❌ Erro ao fazer requisição: {str(e)}")
            raise


def main():
    """Função principal para testar a API de Erase"""
    
    print("="*60)
    print("🔒 SEON Erase API - Teste de Deleção GDPR")
    print("="*60)
    
    # Configurações - AJUSTAR CONFORME NECESSÁRIO
    BASE_URL = os.getenv("SEON_BASE_URL", "https://api.seon.io")
    API_KEY = os.getenv("SEON_API_KEY", "")  # Definir via variável de ambiente
    
    # Domínios do VerifyMyAge - using FRAUD as the domain identifier
    DOMAINS = [os.getenv("SEON_DOMAIN", "FRAUD")]  # SEON domain identifier
    
    # Emails de teste para deletar
    TEST_EMAILS = [
        os.getenv("TEST_EMAIL_1", "test_email_1@example.com"),
        os.getenv("TEST_EMAIL_2", "test_email_2@example.com")
    ]
    
    if not API_KEY:
        print("\n⚠️  AVISO: API Key não configurada!")
        print("Por favor, defina a variável de ambiente SEON_API_KEY")
        print("Exemplo: export SEON_API_KEY='sua_chave_aqui'")
        return
    
    # Criar cliente da API
    client = SEONEraseAPI(BASE_URL, API_KEY)
    
    print(f"\n🔧 Configuração:")
    print(f"  - URL Base: {BASE_URL}")
    print(f"  - Domínios: {', '.join(DOMAINS)}")
    print(f"  - Emails para deletar: {', '.join(TEST_EMAILS)}")
    
    # Opção 1: Deletar emails sem range de data (processa todos os registros)
    print("\n\n📝 Teste 1: Deletar emails sem range de data")
    print("-"*40)
    
    try:
        result = client.delete_by_emails(
            domains=DOMAINS,
            emails=TEST_EMAILS
        )
        
        print(f"\n📊 Resultado do Teste 1:")
        print(json.dumps(result, indent=2))
        
    except Exception as e:
        print(f"❌ Erro no Teste 1: {str(e)}")
    
    # Opção 2: Deletar emails com range de data (últimos 7 dias)
    print("\n\n📝 Teste 2: Deletar emails com range de data (últimos 7 dias)")
    print("-"*40)
    
    try:
        # Definir range de datas
        end_date = datetime.now()
        start_date = end_date - timedelta(days=7)
        
        print(f"  - Data inicial: {start_date.isoformat()}")
        print(f"  - Data final: {end_date.isoformat()}")
        
        result = client.delete_by_emails(
            domains=DOMAINS,
            emails=TEST_EMAILS,
            start_date=start_date,
            end_date=end_date
        )
        
        print(f"\n📊 Resultado do Teste 2:")
        print(json.dumps(result, indent=2))
        
    except Exception as e:
        print(f"❌ Erro no Teste 2: {str(e)}")
    
    print("\n\n" + "="*60)
    print("⚠️  NOTAS IMPORTANTES:")
    print("  1. O processo de deleção pode levar até 2 dias para ser concluído")
    print("  2. Use o request_id retornado para rastrear o status da deleção")
    print("  3. Certifique-se de que os domínios estão corretos")
    print("  4. A API Key deve ter permissões para operações de Erase")
    print("="*60)


if __name__ == "__main__":
    main()