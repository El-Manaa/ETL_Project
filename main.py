from extract import *
from transform import *
from db import write_data


def main():
    blb_df = transform_FctTab(
        extract_LigneBonLivraison(),
        extract_BonLivraison_df()
    )
    print("Let's write the data into Fct_BonLivraison")
    write_data(blb_df, "Fct_BonLivraison")
    print("Loading is finished")


if __name__ == "__main__":
    main()
