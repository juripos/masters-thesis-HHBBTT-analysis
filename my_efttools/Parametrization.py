import re, itertools
from typing import Callable
import numpy as np

# from Config import ParamConfig

class Parametrization:

    @staticmethod
    def to_polynomial(parametrization):

        poly_string = ""

        for (operator_content, coeff) in parametrization:
            contained_operators = set(operator_content)
            operator_powers = map(operator_content.count, contained_operators)

            poly_string += " + ({}) * ".format(coeff)
            for operator_power, operator in zip(operator_powers, contained_operators):
                poly_string += "{}^{}".format(operator, operator_power)

        return poly_string[3:]  # removing the leading "+"

    @staticmethod
    def to_tex_string(parametrization, coeff_formatter = lambda coeff: str(coeff), operator_formatter = lambda op: op, term_veto = lambda coeff: False, sorter = lambda term: 1):
        prepared_terms = []

        for (operator_content, coeff) in parametrization:
            contained_operators = set(operator_content)
            operator_powers = map(operator_content.count, contained_operators)

            coeff_formatted = coeff_formatter(coeff)
            if term_veto(coeff_formatted):
                continue

            prepared_term =  coeff_formatted

            for operator_power, operator in zip(operator_powers, contained_operators):
                formatted_operator = operator_formatter(operator)

                if operator_power > 1:
                    prepared_term += " \\,\\left( {op_name} \\right)^{{{power}}} ".format(op_name = formatted_operator, power = operator_power)        
                else:
                    prepared_term += " \\,{}".format(formatted_operator)

            prepared_terms.append(prepared_term)

        # now put the terms in the correct order
        sorted_terms = sorted(prepared_terms, key = sorter)
        tex_string = " ".join(sorted_terms).lstrip('+')

        return tex_string

    @staticmethod
    def from_orders(data, orders = [1], tolerance = 1e-10, operator_names = ["spaceHolder"], data_errs = None, polynomial : Callable[[float,float,], list[float]] = None, legend = None):  # operator_names = ParamConfig.top_config["operators_SMEFTsim"]
        """
        Given data in a certain format (explained below), extract terms of the requested order.
        The data needs to be passed in the form {'wilson_data': ..., 'xsec_relative'}, where 'wilson_data'
        holds the numerical values of the subset of Wilson coefficients that is being fitted, and 
        'xsec_relative' is the relative, SM-subtracted cross section (sigma - sigma_SM) / (sigma_SM) 
        that corresponds to these parameters.

        polynomial must take *xval as input where e.g. cgghh, ctthh = xval
        """
        if polynomial is None or legend is None or data_errs is None:
            raise TypeError(f"The polynomial function and the legend and the data_errs have to be provided, but where {polynomial}, {legend}, {data_errs}.")
        
        if orders == [0]:
            print("asked to produce trivial parametrisation, can do it right away")
            return [(['one'], 1.0)]

        from scipy.linalg import lstsq

        # assemble the individual 'x'- and 'y'-values for this fit
        xvals = []
        yvals = []

        for cur_run in data:
            wilson = cur_run["wilson_data"]
            xsec_relative = cur_run["xsec_relative"]

            # make sure to put the Wilson coefficient values into the correct order
            cur_input = np.array([wilson[op_name] for op_name in operator_names])
            xvals.append(cur_input)
            yvals.append(xsec_relative)

        # print("using the following inputs to fit:")
        # print("operator_names = {}".format(operator_names))
        # print("xvals = {}".format(xvals))
        # print("yvals = {}".format(yvals))

        # need to solve a linear least-squares problem to obtain an order-M parametrization
        # assemble the matrix that multiplies the vector (theta_1^M, theta_2^M, ..., theta_1^(M-1) * theta_2, ...)
        def assemble_design_matrix_row(xval, orders=None, comb_lambda=None, startval=1.0, polynomial=polynomial):
            """
            Assemble a single design-matrix row for the custom monomial basis.
            xval must be a list or array in fixed order:
                [ctth, ctthh, chhh, cgghh]
            """
            rowvect = polynomial(*xval)
            return rowvect
        
        def assemble_invers_sqrt_cov_matrix(yerrs):
            cov = []
            for index, err in enumerate(yerrs):
                cov_row = np.zeros_like(yerrs)
                cov_row[index] = 1/err if err != 0 else 1e10
                cov.append(list(cov_row))
            return cov

        # get the design matrix A and the rhs b of this llsq problem
        A = []
        b = []
        for xval, yval in zip(xvals, yvals):
            row = np.array(assemble_design_matrix_row(xval, orders = orders))
            A.append(row)
            b.append(yval)

        A = np.array(A)
        print(A)
        C = np.array(assemble_invers_sqrt_cov_matrix(data_errs))
        b = np.array(b)

        A = np.dot(C,A)
        b = np.dot(C,b)

        # for bookkeeping, print the legend
        # print("The legend is hardcoded: ")
        # print(legend)

        # print("using the following design matrix with shape {}:".format(np.shape(A)))
        # print(A)

        # print("using the following rhs with shape {}:".format(np.shape(b)))
        # print(b)

        # print(C)

        # normally, always expect a square matrix here:
        if np.shape(A)[0] == np.shape(A)[1]:
            print("Got a quadratic design matrix, will allow to fix the coefficients uniquely.")
        elif np.shape(A)[0] > np.shape(A)[1]:
            print("Got more runs than necessary, will potentially lead to inconsistencies: watch the returned quality measure!")
        elif np.shape(A)[0] < np.shape(A)[1]:
            raise RuntimeError("Error: Got too few runs to do anything. Will not attempt the parametrization!")
                
        # solve the llsq problem
        coeffs, chisq, rnk, singval = lstsq(A, b, lapack_driver = 'gelsy')
        print("chi2",chisq, np.shape(b)[0])

        # check the quality of the solution (chisq per dof)
        # chisq = np.sum(np.square(A.dot(coeffs) - b)) / np.shape(b)[0]  # this was originally here. The np.shape(b)[0] is 9
        chisq = np.sum(np.square(A.dot(coeffs) - b))
        chisqred = chisq / (np.shape(A)[0] - np.shape(A)[1])
        
        import scipy.stats
        # print("chi2.2",chisq, np.shape(b)[0], b)
        # print("chi2red: ", chisqred)
        # print(np.shape(b), np.shape(A),"dof:", (np.shape(A)[0] - np.shape(A)[1]))
        # print("p-value? :", scipy.stats.chi2.sf(chisq, (np.shape(A)[0] - np.shape(A)[1])))
        p_value = scipy.stats.chi2.sf(chisq, (np.shape(A)[0] - np.shape(A)[1]))
        # raise ValueError("take a break")

        if chisqred > tolerance:
            raise RuntimeError("Error: solution of linear least-squares problem failed to converge. Residue = {}, which is larger than the required tolerance!".format(chisq))

        # assemble the return value
        # if len(orders) > 1 and 0 in orders:
        #     # are asked to include the zeroth-order (i.e. constant) term
        #     retlist = [(['one'], 1.0)]
        # else:
        #     retlist = []

        retlist = []

        for term_desc, coeff_val in zip(legend, coeffs):
            retlist.append((term_desc, coeff_val.tolist()))

        # if ['1'] == legend[-1]:
        #     retlist.append((['one'], 1.0))

        print("Extracted parametrisation with a resulting chisq = {}".format(chisq))
        return retlist, p_value, chisqred

    @staticmethod
    def get_chisq(xvals, yvals, model):
        chisq = 0.0
        for xval, yval in zip(xvals, yvals):
            yval_pred = model(xval)
            chisq += np.square(yval_pred - yval)
        return chisq
