from sqlalchemy.orm import Mapped, mapped_column, relationship, declared_attr
from sqlalchemy import ForeignKey
from typing import ClassVar

# Base Declarativa, Engine, Session Local etc. (omiti para foco)
class TenantBase:
    """
    Classe Abstrata Mapeada (Mixin) para adicionar as colunas 
    de Tenant ID e o relacionamento a qualquer modelo.
    """
    
    # 1. Marca como abstrata: 
    #    Esta classe NÃO será materializada como tabela no banco de dados.
    __abstract__: ClassVar[bool] = True

    # 2. Definição da Chave Estrangeira
    #    mapped_column(ForeignKey("universities.id")) garante a referência à tabela do Tenant.
    #    index=True é crucial para performance em um banco multi-tenant.
    university_id: Mapped[int] = mapped_column(
        ForeignKey("universities.id"), 
        index=True, 
        comment="ID do Tenant proprietário deste registro"
    )

    # 3. Definição do Relacionamento
    #    Define a relação para acessar o objeto University a partir do objeto herdeiro.
    #    lazy='joined' (ou selectin) é bom para evitar N+1 queries.
    @declared_attr
    def university(cls) -> Mapped["UniversityModel"]:
        """
        Retorna o relacionamento de volta para a classe University.
        O 'cls' aqui é a classe que está HERDANDO (e.g., WaterSystemModel).
        """
        # Você pode usar um padrão 'sem back_populates' aqui, 
        # ou forçar o back_populates na classe filha.
        return relationship(
            "UniversityModel", 
            # O back_populates deve ser definido na classe filha, 
            # ou você pode usar uma lógica mais complexa baseada no 'cls'
            # Se você omitir o back_populates, o SQLAlchemy gerará um aviso, mas funcionará.
        )