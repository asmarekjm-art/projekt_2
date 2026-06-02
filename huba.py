import pandas as pd

    class HUBA:

        def __init__(self, file_path):
            self.data = pd.read_excel(file_path, engine="odf")

        def show_columns(self):
            return self.data.columns.tolist()

        def patient_count(self):
            return len(self.data)

        def preview_data(self):
            return self.data.head()
    def __init__(self, file_path):
        self.data = pd.read_excel(file_path)

    def show_columns(self):
        return self.data.columns.tolist()

    def patient_count(self):
        return len(self.data)

    def preview_data(self):
        return self.data.head()

