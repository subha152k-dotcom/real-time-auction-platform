import csv


class CSVExport:

    @staticmethod
    def write_csv(file_path: str, headers: list, rows: list):

        with open(
            file_path,
            mode="w",
            newline="",
            encoding="utf-8",
        ) as file:

            writer = csv.writer(file)

            writer.writerow(headers)

            writer.writerows(rows)

        return file_path