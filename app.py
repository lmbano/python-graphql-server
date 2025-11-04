from flask import Flask
from flask_graphql import GraphQLView
import graphene
from datetime import datetime
from flask_cors import CORS

# User Type
class User(graphene.ObjectType):
    id = graphene.ID()
    name = graphene.String()
    email = graphene.String()
    created_at = graphene.String()

# Server Info Type
class ServerInfo(graphene.ObjectType):
    name = graphene.String()
    language = graphene.String()
    version = graphene.String()
    framework = graphene.String()

# Sample data
users_data = [
    {
        'id': '1',
        'name': 'Alice Johnson', 
        'email': 'alice@example.com',
        'created_at': datetime.now().isoformat()
    },
    {
        'id': '2', 
        'name': 'Bob Smith', 
        'email': 'bob@example.com',
        'created_at': datetime.now().isoformat()
    },
]

next_id = 3

# Input Type for Mutations
class UserInput(graphene.InputObjectType):
    name = graphene.String(required=True)
    email = graphene.String(required=True)

# Queries
class Query(graphene.ObjectType):
    hello = graphene.String()
    users = graphene.List(User)
    user = graphene.Field(User, id=graphene.ID(required=True))
    server_info = graphene.Field(ServerInfo)
    
    def resolve_hello(self, info):
        return "Hello from Python GraphQL Server! 🐍"
    
    def resolve_users(self, info):
        return users_data
    
    def resolve_user(self, info, id):
        for user in users_data:
            if user['id'] == id:
                return user
        return None
    
    def resolve_server_info(self, info):
        return ServerInfo(
            name="Python GraphQL Server",
            language="Python",
            version="1.0.0",
            framework="Flask + Graphene"
        )

# Mutations
class AddUser(graphene.Mutation):
    class Arguments:
        user_data = UserInput(required=True)
    
    user = graphene.Field(User)
    
    def mutate(self, info, user_data):
        global next_id
        new_user = {
            'id': str(next_id),
            'name': user_data.name,
            'email': user_data.email,
            'created_at': datetime.now().isoformat()
        }
        users_data.append(new_user)
        next_id += 1
        return AddUser(user=new_user)

class Mutation(graphene.ObjectType):
    add_user = AddUser.Field()

schema = graphene.Schema(query=Query, mutation=Mutation)

# Create Flask app
app = Flask(__name__)
CORS(app)

app.add_url_rule(
    '/graphql',
    view_func=GraphQLView.as_view(
        'graphql',
        schema=schema,
        graphiql=True  # Enable GraphiQL interface
    )
)

@app.route('/')
def home():
    return {
        "message": "Python GraphQL Server is running!",
        "endpoints": {
            "graphql": "/graphql",
            "graphiql": "/graphql (open in browser)"
        },
        "environment": "Python Flask"
    }

if __name__ == '__main__':
    print("=================================")
    print("🐍 Python GraphQL Server Starting")
    print("=================================")
    print("GraphQL endpoint: http://localhost:5000/graphql")
    print("Environment: Python Flask + Graphene")
    print("=================================")
    app.run(host='0.0.0.0', port=5000, debug=True)
