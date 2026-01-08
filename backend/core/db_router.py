# class DatabaseRouter:
#     def db_for_read(self, model, **hints):
#         if model._meta.app_label == 'tasks':
#             return 'tasks_db'
#         return 'default'

#     def db_for_write(self, model, **hints):
#         if model._meta.app_label == 'tasks':
#             return 'tasks_db'
#         return 'default'


class DatabaseRouter:
    def db_for_read(self, model, **hints):
        if model._meta.app_label == 'tasks':
            return 'tasks_db'
        return 'default'

    def db_for_write(self, model, **hints):
        if model._meta.app_label == 'tasks':
            return 'tasks_db'
        return 'default'

    def allow_migrate(self, db, app_label, model_name=None, **hints):
        if app_label == 'tasks':
            return db == 'tasks_db'
        return db == 'default'
