"""With several bases, Python searches the classes of __mro__ in order."""


class Exportable:
    def label(self) -> str:
        return "exportable"

    def export(self) -> str:
        return f"export as {self.label()}"


class Auditable:
    def label(self) -> str:
        return "auditable"

    def audit(self) -> str:
        return "audit trail kept"


class Report(Exportable, Auditable):   # bases are searched left to right
    pass


report = Report()
mro = [cls.__name__ for cls in Report.__mro__]
print(mro)                     # -> ['Report', 'Exportable', 'Auditable', 'object']
print(report.audit())          # -> audit trail kept
print(report.label())          # -> exportable
