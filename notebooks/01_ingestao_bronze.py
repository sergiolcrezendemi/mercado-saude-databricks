# Databricks notebook source
# mercado-saude-databricks — Ingestao Bronze
dbutils.widgets.text("catalog", "saude_dev")
catalog = dbutils.widgets.get("catalog")
# TODO: apontar para a fonte real (ver link da base no README.md)
