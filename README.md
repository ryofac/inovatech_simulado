# SISTEMA DE GESTÃO DE AUXÍLIO SOCIAL (SISGEAS)
O SISGEAS é um sistema inovador para concessão de auxílios financeiros temporários. O sistema representa uma platafrorma de gestão para assistentes sociais cadastrarem beneficiários e os devidos benefícios recebidos. Ao realizar a validação automática baseada na renda dos beneficiários, o sistema fornece valor para funcionários públicos da Secretaria de Assistencia Social e Cidadania, garantindo que consigam cumprir seu papel de forma efetiva.

O SISGEAS é um sistema fullstack, que consiste em uma API REST responsável unicamente pela lógica de validação e regras de negócio do sistema, enquanto também possui um frontend reativo que funciona como uma interface de integração com o operador final. Abaixo são detalhados os módulos do projeto:

## Backend

A aplicação backend foi desenvolvida com o framework Django, utilizando da biblioteca para contrução de APIs RESTful Django Rest Framework. Essa implementação garante separação clara das regras de negócio em recursos, essenciais para o funcionamento da aplicação.

### Arquitetura
A arquitetura escolhida foi inspirada na MVT padrão do django porém adaptada para os componentes de construção de APIs do DRF, a camada de templates é substituida pela camada de API (ViewSets, APIViews e validação com Serializers)

```plain
./template/ - Configurações gerais do projeto

./core - Aplicação django responsável pelas definições de gerenciamento próprias da aplicação (Ex: Model User customizado)

./core/api - Contém detalhes da camada de API

./core/api/serializers - Serializadores (Validadores) de dados JSON
./core/api/views - Rotas da aplicação

./benefit - Aplicação django responsável pelo gerenciamento de benefícios e beneficiados

./benefit/api - Contém detalhes da camada de API
```


### Stack Técnica
* Django + Django REST Framework: Responsável por gerenciar a regra de negócio
* Django Filter: Realiza criação de filtros avançados
* DRF Spectacular: Fornece visualização da documentação conforme especificação OpenAPI 3.0

### Como executar a aplicação
A aplicação utiliza o runner default do django (python manage.py `<comando>` para realizar algumas ações)

#### Iniciando a aplicação:
Para iniciar a aplicação, é necessário:

* Sincronizar o banco de dados local com as migrações mais recentes
```bash
    python manage.py migrate
```

* Criar um usuário padrão segundo o especificado pelo documento de requisitos:
```bash
    python manage.py createsuperuser
```
Após isso basta inserir as informações padrão do campo de usuário presentes no edital

> Obs. (O campo email foi incluido por fins de segurança e futura validação automática por meio do cadastro dos servidores com um possível provedor de email comum) 

* Inicializar a aplicação
Esse comando é responsável por iniciar a aplicação:

```bash
    python manage.py runserver
```

Após isso a aplicação estará escutando na porta 8000

### Documentação
Uma documentação completa da aplicação seguindo os specs da OpenAPI 3.0 é servido no formato (Sweager)[http://localhost:8000/api/docs] e (Redoc)[http://localhost:8000/api/redoc]

### Observações
* A implementação da rota de refresh é fundamental para garantir a rotatividade dos tokens e a segurança da aplicação, mas não foi integrada por conta da complexidade envolvida que não seria compatível com o aspecto MVP do produto final da prova

## Frontend
Consiste em uma aplicação minimalista que valida a lógica de login utilizando React e axios

### Como executar a aplicação
#### Iniciando a aplicação:
Para iniciar a aplicação, é necessário:
```bash
    npm run dev
```

A aplicação estará escutando na porta 5134
