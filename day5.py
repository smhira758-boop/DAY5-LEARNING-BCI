
import mne

sample_data_folder = mne.datasets.sample.data_path()
sample_raw_data_file = sample_data_folder / "MEG" / "sample" / "sample_audvis_raw.fif"
raw = mne.io.read_raw_fif(sample_raw_data_file, preload=True)
raw_eeg = raw.copy().pick_types(meg=False, eeg=True)

raw_filtered =raw_eeg.copy().filter(1,100)

psd = raw_filtered.compute_psd()
psds , freqs = psd.get_data(return_freqs=True)

alpha_mask = (freqs >=8) &(freqs <=13)
beta_mask = (freqs >13) & (freqs <30)
theta_mask = (freqs >=4) &(freqs <=8)
gamma_mask = (freqs >30) & (freqs <100)
delta_mask = (freqs >=1) &(freqs <=4)

alpha_power = psds[:,alpha_mask].mean()
beta_power = psds[:,beta_mask].mean()
theta_power = psds[:,theta_mask].mean()
gamma_power = psds[:,gamma_mask].mean()
delta_power = psds[:,delta_mask].mean()

focus_score = beta_power/alpha_power
deep_thinking_score = gamma_power/beta_power
sleeping_score = delta_power/theta_power
relaxed_score =alpha_power/theta_power

print("Alpha power :" , alpha_power)
print("Beta power :" , beta_power)
print("Theta power :" , theta_power)
print("Gamma power :" , gamma_power)
print("Delta power :" , delta_power)


print("Focus score :" , focus_score)
print("Deep thinking score :" , deep_thinking_score)
print("Sleeping score :" , sleeping_score)
print("Relaxed score :" , relaxed_score)


total_power = alpha_power + beta_power +theta_power + gamma_power + delta_power
print("Total power:",total_power)

delta_perchantage= delta_power/total_power *100
theta_perchantage= theta_power/total_power *100
alpha_perchantage= alpha_power/total_power *100
beta_perchantage= beta_power/total_power *100
gamma_perchantage= gamma_power/total_power *100

print("Delta perchantage:",delta_perchantage,"%")
print("Theta perchantage:",theta_perchantage,"%")
print("Alpha perchantage:",alpha_perchantage,"%")
print("Beta perchantage:",beta_perchantage,"%")
print("Gamma perchantage:",gamma_perchantage,"%")



if focus_score > 1:
    print("State: FOCUSED")
elif deep_thinking_score >1:
    print("State: DEEP THINKING")
elif sleeping_score >4:
    print("State : SlEEPING")
elif relaxed_score >1:
    print("State : RELAXED")
else:
    print("Need to recheck the data")

print("maye good checker")


if alpha_power >beta_power>gamma_power:
    print("MAYBE RELAXED")
elif beta_power>alpha_power>gamma_power:
    print("MAYBE FOCUSED")
elif gamma_power>beta_power > alpha_power:
    print("MAYBE DEEP THINKING")
