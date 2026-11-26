.PHONY: up down logs test lint
up:
	cp -n .env.example .env || true
	docker compose up --build
down:
	docker compose down
logs:
	docker compose logs -f
test:
	cd backend && pytest
	cd ml && pytest
lint:
	ruff check backend ml digital-twin automation
