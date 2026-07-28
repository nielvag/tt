import pandas as pd
import json
import os

# Mapeamento dos arquivos JSON disponíveis no diretório
arquivos = [
    "resultados-Rose-D-Barros.json", "Rose-D-Barros-discurso.json",
    "resultados-Thiago-dos-Reis.json", "Thiago-dos-Reis-discurso.json",
    "resultados-Guga-Noblat.json", "Guga-Noblat-discurso.json",
    "resultados-Kim-Paim.json", "Kim-Paim-discurso.json",
    "resultados-Reinaldo-Azevedo.json", "Reinaldo-Azevedo-discurso.json"
]

relatorio_contagem = []
inconsistencias = []

for arquivo in arquivos:
    print(arquivo)
    with open('/Users/nielsonvagno/Documents/tese - cópia/jornalistas-influenciadores/resultados/' + arquivo, encoding='utf-8') as f:
        dados = json.load(f)
    
    df = pd.DataFrame(dados)
    
    # 1. Validação de Estrutura e Inconsistências (Data Quality)
    mascara_nulos = df['resposta_json'].isnull()
    if mascara_nulos.any():
        ids_afetados = df[mascara_nulos]['id'].tolist()
        inconsistencias.append({
            "Arquivo": arquivo,
            "Erro": "Valor 'null' na chave 'resposta_json'",
            "IDs Afetados": ids_afetados
        })
        
        # Correção via código: substitui null por estrutura vazia equivalente
        # ({} para análise de discurso, [] para análise de conteúdo)
        estrutura_vazia = {} if "discurso" in arquivo else []
        df.loc[mascara_nulos, 'resposta_json'] = df.loc[mascara_nulos, 'resposta_json'].apply(lambda x: estrutura_vazia)

    # 2. Contagem Inicial de IDs únicos
    total_textos = df['id'].nunique()
    
    # 3. Metadados do Autor e Tipo de Análise
    tipo_analise = "Discurso" if "discurso" in arquivo else "Conteúdo"
    autor = arquivo.replace(".json", "").replace("resultados-", "").replace("-discurso", "").replace("-", " ")
    
    relatorio_contagem.append({
        "Autor": autor,
        "Tipo de Análise": tipo_analise,
        "Total de Textos": total_textos
    })

# Exibição dos resultados
df_contagem = pd.DataFrame(relatorio_contagem)
print("--- RELATÓRIO DE INCONSISTÊNCIAS ---")
print(pd.DataFrame(inconsistencias))

print("\n--- CONTAGEM DE TEXTOS POR AUTOR E ARQUIVO ---")
print(df_contagem.pivot(index='Autor', columns='Tipo de Análise', values='Total de Textos'))