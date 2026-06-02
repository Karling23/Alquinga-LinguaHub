<div align="center">

<img src="https://ute.edu.ec/wp-content/uploads/2021/08/LogoUteTrans.png" alt="UTE - Escuela de Tecnologías" width="250"/>

</div>

<hr>
<br>

<div style="border-left: 4px solid #1e88e5; padding-left: 15px; margin-top: 20px;">

<p><strong>Universidad Tecnológica Equinoccial</strong></p>

<p><strong>Escuela de Tecnologías</strong></p>

<p><strong>Carrera:</strong> Desarrollo de Software</p>

<p><strong>Asignatura:</strong> Programación IV</p>

</div>

<br><br>

<p><strong>Tema:</strong> SEMINARIO DE INTEGRACIÓN-EXAMEN CRUD y Ejercicios Backend Django INDIVIDUAL</p>

<br><br>

<p><strong>Trabajo:</strong> N-001</p>

<p><strong>Fecha:</strong> 2/06/2026</p>

<p><strong>Presentado por:</strong></p>

<ul>
  <li>Alquinga Carlos</li>
</ul>

<p><strong>Docente:</strong> Francisco Javier Higuera González </p>

<hr>

# API Sistema de Gestion . Academia "LinguaHub"

```bash
#Configuracion de Postgres

CREATE USER linguahub_user WITH PASSWORD 'admin123';
CREATE DATABASE linguahub_db OWNER linguahub_user;

\c linguahub_db

ALTER SCHEMA public OWNER TO linguahub_user;
GRANT ALL ON SCHEMA public TO linguahub_user;
GRANT CREATE ON SCHEMA public TO linguahub_user;

ALTER DEFAULT PRIVILEGES FOR USER linguahub_user IN SCHEMA public
GRANT ALL ON TABLES TO linguahub_user;

ALTER DEFAULT PRIVILEGES FOR USER linguahub_user IN SCHEMA public
GRANT ALL ON SEQUENCES TO linguahub_user;

ALTER DEFAULT PRIVILEGES FOR USER linguahub_user IN SCHEMA public
GRANT ALL ON FUNCTIONS TO linguahub_user;

\q

# Configurar variables de entorno
.env
DEBUG=1
SECRET_KEY=dev-secret-key
DB_NAME=linguahub_db
DB_USER=linguahub_user
DB_PASSWORD=admin123
DB_HOST=127.0.0.1
DB_PORT=5432

# Mongo sin Docker: servicio local
MONGO_URI=mongodb://127.0.0.1:27017
MONGO_DB=linguahub_db

CORS_ORIGIN=http://localhost:5173

#Archico JSON para postman
{
	"info": {
		"_postman_id": "9f09cba5-96e1-45bb-829e-93bee0fdafcf",
		"name": "LinguaHub",
		"schema": "https://schema.getpostman.com/json/collection/v2.1.0/collection.json",
		"_exporter_id": "44456971",
		"_collection_link": "https://karling-349996.postman.co/workspace/Karling's-Workspace~a26f41fd-ce7d-4d07-8467-f43b643a343d/collection/44456971-9f09cba5-96e1-45bb-829e-93bee0fdafcf?action=share&source=collection_link&creator=44456971"
	},
	"item": [
		{
			"name": "Auth",
			"item": [
				{
					"name": "register",
					"request": {
						"method": "POST",
						"header": [],
						"body": {
							"mode": "raw",
							"raw": "{\n    \"username\": \"admin1\",\n    \"email\": \"admin@admin.com\",\n    \"password\": \"Admin123!\"\n}",
							"options": {
								"raw": {
									"language": "json"
								}
							}
						},
						"url": {
							"raw": "http://127.0.0.1:8000/api/auth/register/",
							"protocol": "http",
							"host": [
								"127",
								"0",
								"0",
								"1"
							],
							"port": "8000",
							"path": [
								"api",
								"auth",
								"register",
								""
							]
						}
					},
					"response": []
				},
				{
					"name": "login",
					"request": {
						"method": "POST",
						"header": [],
						"body": {
							"mode": "raw",
							"raw": "{\n    \"username\": \"admin\",\n    \"password\": \"Admin1234!\"\n}",
							"options": {
								"raw": {
									"language": "json"
								}
							}
						},
						"url": {
							"raw": "http://127.0.0.1:8000/api/auth/login/",
							"protocol": "http",
							"host": [
								"127",
								"0",
								"0",
								"1"
							],
							"port": "8000",
							"path": [
								"api",
								"auth",
								"login",
								""
							]
						}
					},
					"response": []
				}
			]
		},
		{
			"name": "Curso",
			"item": [
				{
					"name": "http://127.0.0.1:8000/api/cursos",
					"protocolProfileBehavior": {
						"disableBodyPruning": true
					},
					"request": {
						"auth": {
							"type": "bearer",
							"bearer": [
								{
									"key": "token",
									"value": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoiYWNjZXNzIiwiZXhwIjoxNzgwNDE0NTgyLCJpYXQiOjE3ODA0MTI3ODIsImp0aSI6IjQ5ZDJkNWU4OTU0ODQwZDViOGM1MjI0ZTA4YjRhNzZjIiwidXNlcl9pZCI6IjIifQ.Wf8n-96KqT5729K1G4u_DYf0EtmcIq_iZfQ1pebob1U",
									"type": "string"
								}
							]
						},
						"method": "GET",
						"header": [],
						"body": {
							"mode": "raw",
							"raw": "",
							"options": {
								"raw": {
									"language": "json"
								}
							}
						},
						"url": {
							"raw": "http://127.0.0.1:8000/api/cursos",
							"protocol": "http",
							"host": [
								"127",
								"0",
								"0",
								"1"
							],
							"port": "8000",
							"path": [
								"api",
								"cursos"
							]
						}
					},
					"response": []
				},
				{
					"name": "registrar_cursos",
					"request": {
						"auth": {
							"type": "bearer",
							"bearer": [
								{
									"key": "token",
									"value": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoiYWNjZXNzIiwiZXhwIjoxNzgwNDE3NzU1LCJpYXQiOjE3ODA0MTU5NTUsImp0aSI6ImYxNTQ0NWRiNGQzZDQ5NmY4ZGMzMjg1ZTgzMTgzODMwIiwidXNlcl9pZCI6IjEifQ.iUVnZ1AWxygRqRsG3wQmLK08ppxysBoswrk1RPjR8Xs",
									"type": "string"
								}
							]
						},
						"method": "POST",
						"header": [],
						"body": {
							"mode": "raw",
							"raw": "{\n    \"codigo\": \"1\",\n    \"nombre\": \"A\"\n}",
							"options": {
								"raw": {
									"language": "json"
								}
							}
						},
						"url": {
							"raw": "http://127.0.0.1:8000/api/cursos/",
							"protocol": "http",
							"host": [
								"127",
								"0",
								"0",
								"1"
							],
							"port": "8000",
							"path": [
								"api",
								"cursos",
								""
							]
						}
					},
					"response": []
				}
			]
		},
		{
			"name": "EStudiante",
			"item": [
				{
					"name": "http://127.0.0.1:8000/api/estudiantes/",
					"protocolProfileBehavior": {
						"disableBodyPruning": true
					},
					"request": {
						"auth": {
							"type": "bearer",
							"bearer": [
								{
									"key": "token",
									"value": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoiYWNjZXNzIiwiZXhwIjoxNzgwNDE0NTgyLCJpYXQiOjE3ODA0MTI3ODIsImp0aSI6IjQ5ZDJkNWU4OTU0ODQwZDViOGM1MjI0ZTA4YjRhNzZjIiwidXNlcl9pZCI6IjIifQ.Wf8n-96KqT5729K1G4u_DYf0EtmcIq_iZfQ1pebob1U",
									"type": "string"
								}
							]
						},
						"method": "GET",
						"header": [],
						"body": {
							"mode": "raw",
							"raw": "",
							"options": {
								"raw": {
									"language": "json"
								}
							}
						},
						"url": {
							"raw": "http://127.0.0.1:8000/api/estudiantes/",
							"protocol": "http",
							"host": [
								"127",
								"0",
								"0",
								"1"
							],
							"port": "8000",
							"path": [
								"api",
								"estudiantes",
								""
							]
						}
					},
					"response": []
				},
				{
					"name": "registrar_estudiante",
					"request": {
						"auth": {
							"type": "bearer",
							"bearer": [
								{
									"key": "token",
									"value": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoiYWNjZXNzIiwiZXhwIjoxNzgwNDE3NzU1LCJpYXQiOjE3ODA0MTU5NTUsImp0aSI6ImYxNTQ0NWRiNGQzZDQ5NmY4ZGMzMjg1ZTgzMTgzODMwIiwidXNlcl9pZCI6IjEifQ.iUVnZ1AWxygRqRsG3wQmLK08ppxysBoswrk1RPjR8Xs",
									"type": "string"
								}
							]
						},
						"method": "POST",
						"header": [],
						"body": {
							"mode": "raw",
							"raw": "{\n    \"nombre\": \"Carlos\", \n    \"matricula\": \"primera\",\n    \"nota_parcial\": \"50\",\n    \"nota_final\": \"90\", \n    \"aprobado\": \"True\", \n    \"curso\": \"1\"\n}",
							"options": {
								"raw": {
									"language": "json"
								}
							}
						},
						"url": {
							"raw": "http://127.0.0.1:8000/api/estudiantes/",
							"protocol": "http",
							"host": [
								"127",
								"0",
								"0",
								"1"
							],
							"port": "8000",
							"path": [
								"api",
								"estudiantes",
								""
							]
						}
					},
					"response": []
				}
			]
		},
		{
			"name": "Ejercicio_2",
			"item": [
				{
					"name": "New Request",
					"request": {
						"auth": {
							"type": "bearer",
							"bearer": [
								{
									"key": "token",
									"value": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoiYWNjZXNzIiwiZXhwIjoxNzgwNDE0NTgyLCJpYXQiOjE3ODA0MTI3ODIsImp0aSI6IjQ5ZDJkNWU4OTU0ODQwZDViOGM1MjI0ZTA4YjRhNzZjIiwidXNlcl9pZCI6IjIifQ.Wf8n-96KqT5729K1G4u_DYf0EtmcIq_iZfQ1pebob1U",
									"type": "string"
								}
							]
						},
						"method": "POST",
						"header": [],
						"body": {
							"mode": "raw",
							"raw": "{\n    \"nombre\": \"Carlos\", \n    \"matricula\": \"primera\",\n    \"nota_parcial\": \"50\",\n    \"nota_final\": \"90\",\n    \"valor_matricula\": 1000\n}",
							"options": {
								"raw": {
									"language": "json"
								}
							}
						},
						"url": {
							"raw": "http://127.0.0.1:8000/api/academia/",
							"protocol": "http",
							"host": [
								"127",
								"0",
								"0",
								"1"
							],
							"port": "8000",
							"path": [
								"api",
								"academia",
								""
							]
						}
					},
					"response": []
				}
			]
		},
		{
			"name": "http://127.0.0.1:8000/api/",
			"request": {
				"auth": {
					"type": "bearer",
					"bearer": [
						{
							"key": "token",
							"value": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoiYWNjZXNzIiwiZXhwIjoxNzgwNDE0NTgyLCJpYXQiOjE3ODA0MTI3ODIsImp0aSI6IjQ5ZDJkNWU4OTU0ODQwZDViOGM1MjI0ZTA4YjRhNzZjIiwidXNlcl9pZCI6IjIifQ.Wf8n-96KqT5729K1G4u_DYf0EtmcIq_iZfQ1pebob1U",
							"type": "string"
						}
					]
				},
				"method": "GET",
				"header": [],
				"url": {
					"raw": "http://127.0.0.1:8000/api/",
					"protocol": "http",
					"host": [
						"127",
						"0",
						"0",
						"1"
					],
					"port": "8000",
					"path": [
						"api",
						""
					]
				}
			},
			"response": []
		}
	]
}

```