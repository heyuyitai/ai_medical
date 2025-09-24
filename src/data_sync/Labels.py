from types import SimpleNamespace


def labels():
    return SimpleNamespace(
    DISEASE="Disease",
    DEPARTMENT="Department",
    ACOMPANY="Acompany",
    SYMPTOM="Symptom",
    CAUSE="Cause",
    DRUG="Drug",
    FOOD="Food",
    WAY="Way",
    PREVENT="Prevent",
    CHECK="Check",
    TREAT="Treat",
    PEOPLE="People",
    DURATION="Duration"
    )

def relations():
    return SimpleNamespace(
        ACOMPANY="ACOMPANY",
        BELONG="BELONG",
        HAVE="HAVE",
        CAUSE="CAUSE",
        COMMON_USE="COMMON_USE",
        EAT="EAT",
        NOT_EAT="NOT_EAT",
        TRANSMIT="TRANSMIT",
        PREVENT="PREVENT",
        CHECK="CHECK",
        TREAT="TREAT",
        COMMON_ON="COMMON_ON",
        TREAT_DURATION="TREAT_DURATION"
    )

