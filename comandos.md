
<!-- Back -->
<p>
  <button onclick="window.location.href='/'" style="padding:8px 14px;border:1px solid #ddd;border-radius:8px;background:#fff;cursor:pointer">
    ← Voltar
  </button>
</p>

# Rekognition FastAPI – Guia de Instalação, Execução e Testes

Este documento reúne **instalação**, **execução**, **endpoints**, **exemplos** de requisições (cURL e Swagger) e a **explicação de todos os argumentos** dos JSONs.

> **Objetivo**: Prova de conceito para **matching (1:1 e 1:N)** e **liveness** usando **Amazon Rekognition** com backend em **FastAPI (Python)**.

---

## 1) Pré-requisitos

- **Python 3.10+**
- **Conta AWS** (Free Tier disponível). 
- **AWS CLI** instalada e credenciais configuradas.
- Opcional: **virtualenv**

---

## 2) Instalação

```bash
# (Opcional) criar e ativar venv
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Instalar dependências
pip install -r requirements.txt
```

**requirements.txt** (referência):
```txt
fastapi==0.112.0
uvicorn[standard]==0.30.3
boto3==1.34.162
pydantic==2.8.2
```

---

## 3) Configurar credenciais AWS

Configure um usuário **IAM** com permissões mínimas para testes (ex.: Rekognition e, se necessário, S3). Em seguida:

```bash
aws configure
```

Informe:
- **AWS Access Key ID**
- **AWS Secret Access Key**
- **Default region name** → sugerido `us-east-1`
- **Default output format** → `json` (ou em branco)

> Dica: você também pode exportar as variáveis `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY` e `AWS_REGION` diretamente no ambiente.

---

## 4) Variáveis de ambiente (opcional)

```bash
export AWS_REGION=us-east-1
export REK_COLLECTION_ID=faces-dev
export CORS_ORIGINS=http://localhost:3000,http://127.0.0.1:3000
```

Windows (PowerShell):
```powershell
setx AWS_REGION "us-east-1"
setx REK_COLLECTION_ID "faces-dev"
setx CORS_ORIGINS "http://localhost:3000,http://127.0.0.1:3000"
```

---

## 5) Executar o servidor

```bash
uvicorn app.main:app --reload --port 8000
```

- Swagger UI: **http://localhost:8000/docs**
- Healthcheck: **GET /healthz**

---

## 6) Endpoints e Exemplos

### /compare (1:1)

**JSON:**
```json
{
  "source_image_base64": "<imagem1_base64>",
  "target_image_base64": "<imagem2_base64>",
  "similarity_threshold": 80
}
```

- `source_image_base64` → imagem referência (cadastro).
- `target_image_base64` → imagem a comparar (selfie).
- `similarity_threshold` → similaridade mínima (%).

### /collection/create
```json
{ "collection_id": "faces-dev" }
```
- `collection_id` → ID da coleção (banco de faces).

### /collection/index
```json
{
  "collection_id": "faces-dev",
  "image_base64": "<imagem_base64>",
  "external_id": "usuario123"
}
```
- `collection_id` → coleção destino.
- `image_base64` → imagem do usuário.
- `external_id` → identificador único no seu sistema.

### /collection/search
```json
{
  "collection_id": "faces-dev",
  "image_base64": "<imagem_base64>",
  "max_faces": 5,
  "face_match_threshold": 85
}
```
- `collection_id` → coleção a buscar.
- `image_base64` → imagem a identificar.
- `max_faces` → nº máximo de matches.
- `face_match_threshold` → similaridade mínima.

### /liveness/session
```json
{ "client_request_token": "token-unico-usuario" }
```
- `client_request_token` → string única para amarrar sessão (opcional).

### /liveness/result?session_id=<SESSION_ID>
- `session_id` → ID retornado ao criar sessão.
- Resposta inclui: `status`, `confidence`, `passed`.

---

## 7) Gerar Base64 das imagens

```python
import base64, sys, pathlib, mimetypes
p = pathlib.Path(sys.argv[1])
mime = mimetypes.guess_type(p.name)[0] or "image/jpeg"
data = base64.b64encode(p.read_bytes()).decode("utf-8")
print("BASE64:
", data)
print("Data URL:
", f"data:{mime};base64,{data}")
```

---

## 8) Boas práticas

- Proteja a API com **JWT/API Keys**.
- Armazene só **FaceId/ExternalImageId**, não imagens cruas.
- Configure **alertas de custo** na AWS.

---

## 9) Referências

- AWS Rekognition: https://aws.amazon.com/rekognition/
- boto3 Rekognition: https://boto3.amazonaws.com/v1/documentation/api/latest/reference/services/rekognition.html
- FastAPI: https://fastapi.tiangolo.com/

---

Pronto! Agora você tem o guia completo de uso e testes.
