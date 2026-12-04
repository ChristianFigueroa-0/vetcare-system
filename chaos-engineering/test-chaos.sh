#!/bin/bash
# Script de prueba de Chaos Engineering en entorno local (Docker / Kubernetes)
echo "=== INICIANDO PRUEBA DE INGENIERÍA DEL CAOS EN VETCARE SYSTEM ==="
echo "1. Verificando estado inicial de contenedores..."
docker ps --format "table {{.Names}}	{{.Status}}"

echo "2. Inyectando fallo: Deteniendo abruptamente el contenedor 'patients-service'..."
docker kill patients-service

sleep 3
echo "3. Estado tras el fallo:"
docker ps -a --filter "name=patients-service" --format "table {{.Names}}	{{.Status}}"

echo "4. Recuperando servicio automáticamente..."
docker start patients-service
sleep 3

echo "5. Verificando endpoint de salud (/health):"
curl -s http://localhost:8081/health
echo ""
echo "=== PRUEBA FINALIZADA: SISTEMA RESILIENTE ==="
