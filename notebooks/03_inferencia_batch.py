# Databricks notebook source
# mercado-saude-databricks — Job de inferencia em lote
import mlflow
dbutils.widgets.text("catalog", "saude_dev")
catalog = dbutils.widgets.get("catalog")
# TODO: model = mlflow.pyfunc.load_model(f"models:/{catalog}.gold.modelo/Production")
