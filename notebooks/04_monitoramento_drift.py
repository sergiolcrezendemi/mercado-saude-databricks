# Databricks notebook source
# mercado-saude-databricks — Monitoramento de drift
dbutils.widgets.text("catalog", "saude_dev")
catalog = dbutils.widgets.get("catalog")
# TODO: configurar Lakehouse Monitoring sobre a tabela Gold de scores
