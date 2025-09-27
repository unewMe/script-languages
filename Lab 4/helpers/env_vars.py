import os

# Class to manage environment variables
class EnvVarsServ:
    vars = property(lambda self: os.environ)

    def get_env_vars(self, *keys) -> dict[str, str]:
        extracted_elements = {k: self.vars[k] for k in self.vars if
                              any(key in k for key in keys)} if keys else self.vars

        extracted_elements = {k: extracted_elements[k] for k in sorted(extracted_elements)}

        return extracted_elements


    def get_paths_in_env(self, key: str = "PATH") -> list[str]:
        return self.vars.get(key).split(os.pathsep)

    def get_path_dirs(self, key: str = "PATH") -> list[str]:
        return [path for path in self.get_paths_in_env(key) if os.path.exists(path)]

    def get_path_dirs_w_files(self, key: str = "PATH") -> dict[str, list[str]]:
        paths_list = self.get_path_dirs(key)

        return {key: self.list_executable_files(key) for key in paths_list if os.path.isdir(key)}

    def list_executable_files(self, path: str) -> list[str]:
        with os.scandir(path) as entries:
            return [entry.name for entry in entries if entry.is_file() and os.access(entry.path, os.X_OK)]
