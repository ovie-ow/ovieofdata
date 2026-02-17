# import libraries
import pandas as pd, numpy as np, re
from statsmodels.stats.outliers_influence import variance_inflation_factor

# visualisation
import matplotlib.pyplot as plt
import seaborn as sns
import joblib

# ML Libs
from sklearn.pipeline import make_pipeline
from sklearn.base import BaseEstimator, TransformerMixin
import xgboost as xgb
from sklearn.linear_model import LogisticRegression
from sklearn.decomposition import PCA
from sklearn.neighbors import LocalOutlierFactor
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, OrdinalEncoder, StandardScaler
from sklearn.ensemble import AdaBoostClassifier, RandomForestClassifier, IsolationForest
from sklearn.utils.validation import check_is_fitted
from sklearn.model_selection import (
    StratifiedShuffleSplit,
    train_test_split,
    GridSearchCV,
    StratifiedKFold,
)

from sklearn.metrics import (
    confusion_matrix,
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    roc_curve,
    ConfusionMatrixDisplay,
    RocCurveDisplay,
    precision_recall_curve,
    make_scorer,
    fbeta_score,
)

# Sampling libs
from imblearn.under_sampling import (
    RandomUnderSampler,
    TomekLinks,
    NearMiss,
    EditedNearestNeighbours,
)
from imblearn.over_sampling import (
    SMOTE,
    ADASYN,
    SVMSMOTE,
    BorderlineSMOTE,
    RandomOverSampler,
)
from imblearn.combine import SMOTETomek, SMOTEENN
from imblearn import FunctionSampler
from imblearn.pipeline import Pipeline
from imblearn.under_sampling.base import BaseUnderSampler

# other setting
import warnings

warnings.filterwarnings("ignore")
pd.set_option("display.max_columns", None)
pd.set_option("display.max_colwidth", None)


class AddFeatures(BaseEstimator, TransformerMixin):
    def __init__(self, convert_to_cat=True, keep=True, diabp=True, glucose=True):
        self.convert_to_cat = convert_to_cat
        self.keep = keep
        self.diabp = diabp
        self.glucose = glucose

    def fit(self, X, y=None):
        self.feature_names_in_ = list(X.columns)
        out_cols = self.feature_names_in_.copy()

        if self.convert_to_cat:
            out_cols.extend(["age_band", "tachycardia"])
        if not self.keep:
            out_cols = [i for i in out_cols if i not in ["AGE", "HEARTRTE"]]
        if not self.diabp and "DIABP" in out_cols:
            out_cols.remove("DIABP")
        if not self.glucose and "GLUCOSE" in out_cols:
            out_cols.remove("GLUCOSE")

        self.feature_names_out_ = out_cols
        return self

    def get_feature_names_out(self, input_features=None):
        check_is_fitted(self, "feature_names_out_")
        return np.array(self.feature_names_out_)

    def transform(self, X, y=None):
        X = X.copy()

        if self.convert_to_cat:
            age_bins = [32, 40, 50, 60, 70, 83]
            age_labels = [0, 1, 2, 3, 4]
            X["age_band"] = pd.cut(
                X["AGE"],
                bins=age_bins,
                labels=age_labels,
                include_lowest=True,
                right=False,
            )
            X["tachycardia"] = np.where(X["HEARTRTE"] >= 100, 1, 0)

        cols_to_drop = []

        # FIX: check each column name individually, not as a list
        if not self.keep:
            cols_to_drop.extend([c for c in ["AGE", "HEARTRTE"] if c in X.columns])
        if not self.diabp:
            cols_to_drop.extend([c for c in ["DIABP"] if c in X.columns])
        if not self.glucose:
            cols_to_drop.extend([c for c in ["GLUCOSE"] if c in X.columns])

        X.drop(cols_to_drop, axis=1, inplace=True)
        return X


class RemoveOutliers(BaseUnderSampler):
    def __init__(self, contamination=0.1, method="iso", n_estimators=200, **kwargs):
        super().__init__()
        self.contamination = contamination
        self.method = method
        self.n_estimators = n_estimators
        self.sampling_strategy = "auto"
        self.stat_removals = kwargs

    def iqr_method(self, X, y):
        q1 = np.percentile(X, 25, axis=0)
        q3 = np.percentile(X, 75, axis=0)
        iqr = q3 - q1
        lb = q1 - 1.5 * iqr
        ub = q3 + 1.5 * iqr
        # create mask
        mask = np.all((X >= lb) & (X <= ub), axis=1)
        return X[mask], y[mask]

    def _fit_resample(self, X, y):
        if self.method == None:
            return X, y
        if self.method == "iso":
            iso = IsolationForest(
                contamination=self.contamination,
                random_state=24,
                n_estimators=self.n_estimators,
            )
            mask = iso.fit_predict(X) == 1
        elif self.method == "lof":
            lof = LocalOutlierFactor(contamination=self.contamination)
            mask = lof.fit_predict(X) == 1
        elif self.method == "iqr":
            sampler = FunctionSampler(func=self.iqr_method)
            X, y = sampler.fit_resample(X, y)
            return X, y
        else:
            raise ValueError(f"Expected 'iso' or 'lof' or 'iqr' got '{self.method}'")

        return X[mask], y[mask]


class SampleMethods(BaseEstimator):
    def __init__(
        self, method=None, sampling_strategy="auto", random_state=24, **kwargs
    ):
        self.method = method
        self.sampling_strategy = sampling_strategy
        self.random_state = random_state
        self.sampler_params = kwargs
        self.sampler_ = None

    def _get_sampler(self):
        if self.method == "smote":
            return SMOTE(
                sampling_strategy=self.sampling_strategy,
                random_state=self.random_state,
                **self.sampler_params,
            )
        elif self.method == "adasyn":
            return ADASYN(
                sampling_strategy=self.sampling_strategy,
                random_state=self.random_state,
                **self.sampler_params,
            )
        elif self.method == "random_over":
            return RandomOverSampler(
                sampling_strategy=self.sampling_strategy,
                random_state=self.random_state,
                **self.sampler_params,
            )
        elif self.method == "borderline_smote":
            return BorderlineSMOTE(
                sampling_strategy=self.sampling_strategy,
                random_state=self.random_state,
                **self.sampler_params,
            )

        elif self.method == "random_under":
            return RandomUnderSampler(
                sampling_strategy=self.sampling_strategy,
                random_state=self.random_state,
                **self.sampler_params,
            )

        elif self.method == "tomek":
            return TomekLinks(
                sampling_strategy=self.sampling_strategy, **self.sampler_params
            )

        elif self.method == "enn":
            return EditedNearestNeighbours(
                sampling_strategy=self.sampling_strategy,
                random_state=self.random_state,
                **self.sampler_params,
            )

        elif self.method == "smoteenn":
            return SMOTEENN(
                sampling_strategy=self.sampling_strategy,
                random_state=self.random_state,
                **self.sampler_params,
            )

        elif self.method == "smotetomek":
            return SMOTETomek(
                sampling_strategy=self.sampling_strategy,
                random_state=self.random_state,
                **self.sampler_params,
            )
        elif self.method is None:
            return None

        else:
            raise ValueError(
                f"Unknown method '{self.method}'. "
                f"Available methods: 'smote', 'adasyn', 'random_over', 'borderline_smote', "
                f"'random_under', 'tomek', 'enn', 'smoteenn', 'smotetomek'"
            )

    def fit_resample(self, X, y):
        if self.method is None:
            return X, y
        self.sampler_ = self._get_sampler()
        X_res, y_res = self.sampler_.fit_resample(X, y)
        return X_res, y_res

    def fit(self, X, y):
        self.sampler_ = self.get_sampler()
        if self.sampler_ is not None:
            self.sampler_.fit(X, y)
        return self

    def get_params(self, deep=True):
        params = {"method": self.method, "random_state": self.random_state}
        params.update(self.sampler_params)
        return params

    def set_params(self, **params):
        sampler_params = {}
        for k, v in params.items():
            if k in ["method", "sampling_strategy", "random_state"]:
                setattr(self, k, v)
            else:
                sampler_params[k] = v
            self.sampler_params.update(sampler_params)
        return self


class DynamicPreprocessor(BaseEstimator, TransformerMixin):
    def __init__(self, ordinal_cols=["educ"]):
        self.ordinal_cols = ordinal_cols

    def fit(self, X, y=None):
        X = X.copy()
        self.feature_names_in_ = X.columns
        self.numeric_cols_ = [i for i in X.columns if X[i].nunique() > 6]
        # remove ordinal columns
        self.numeric_cols_ = [
            c for c in self.numeric_cols_ if c not in self.ordinal_cols
        ]

        self.categorical_cols_ = [i for i in X.columns if X[i].nunique() <= 6]
        # remove ordinal columns
        self.categorical_cols_ = [
            c for c in self.categorical_cols_ if c not in self.ordinal_cols
        ]
        # define column transformer
        self.column_transformer_ = ColumnTransformer(
            transformers=[
                (
                    "ord",
                    OrdinalEncoder(
                        handle_unknown="use_encoded_value", unknown_value=-1
                    ),
                    self.ordinal_cols,
                ),
                ("nom", OneHotEncoder(handle_unknown="ignore"), self.categorical_cols_),
                ("num", StandardScaler(), self.numeric_cols_),
            ],
            remainder="passthrough",
        )
        self.column_transformer_.fit(X)
        return self

    def transform(self, X):
        return self.column_transformer_.transform(X)

    def get_feature_names_out(self, input_features=None):
        if input_features is None:
            input_features = self.feature_names_in_
        return self.column_transformer_.get_feature_names_out(input_features)
