@echo off
title Mini Orchestrator Dev Servers

REM 백엔드 서버 켜기
start "FastAPI" cmd /k "cd /d C:\mini_orchestrator\backend && uvicorn main:app --reload"

REM 프론트엔드 서버 켜기
start "React" cmd /k "cd /d C:\mini_orchestrator\frontend && npm start"