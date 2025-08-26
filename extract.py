from db import read_data
from polars import date_range, LazyFrame
from datetime import date
from os import getenv


def extract_Date_df() -> LazyFrame:
    return LazyFrame(date_range(
        start=date(2018, 1, 1),
        end=date(2025,12,31),
        eager=True
    ).alias("D_Date"))


def extract_Client_df() -> LazyFrame:
    return read_data(
        getenv("SRC_DB") + ".dbo.T_Client",
        ("Cli_Id", "Cli_Code", "Cli_Libelle")
    )

def extract_Livreur_df() -> LazyFrame:
    return read_data(
        getenv("SRC_DB") + ".dbo.T_Livreur",
        ("Liv_Id", "Liv_Code", "Liv_Matricule", "Liv_Nom", "Liv_Prenom as Liv_Prénom")
    )

def extract_Article_df() -> LazyFrame:
    return read_data(
        getenv("SRC_DB") + ".dbo.T_Article",
        ("Art_Id", "Art_Code", "Art_Libelle"),
    )

def extract_BonLivraison_df() -> LazyFrame:
    print("BonLivraison ready")
    return read_data(
        getenv("SRC_DB") + ".dbo.T_BonLivraison",
        (
            "BLiv_Id",
            "BLiv_Numero",
            "BLiv_MontantHT",
            "BLiv_MontantTTC",
            "Cli_Id",
            "Liv_Id",
            "BLiv_DateCreation"
        )
    )

def extract_LigneBonLivraison() -> LazyFrame:
    print("LigneBonLivraison ready")
    return read_data(
        getenv("SRC_DB") + ".dbo.T_LigneBonLivraison",
        (
            "LBLiv_Id",
            "Art_Tva",
            "LBLiv_Quantite as LBLiv_Quantité",
            "LBLiv_PrixUnitaireHT",
            "LBLiv_PrixUnitaireApresRemise",
            "LBLiv_TotalHT",
            "LBLiv_TotalTVA",
            "LBLiv_TotalTTC",
            "Art_Libelle as BLiv_Libelle",
            "Art_Id",
            "BLiv_Id"
        )
    )
