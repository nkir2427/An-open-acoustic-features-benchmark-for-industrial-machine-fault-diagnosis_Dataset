%% ==========================================================
%  FULL PIPELINE (UPDATED):
%  - RAW + LPF spectrogram images (per WAV)
%  - Compact feature CSVs
%  - FULL spectrogram CSVs (flattened bins)
%  - NEW: Selected-column CSVs (RAW + LPF)
%% ==========================================================

clc; clear;

%% ================= CONFIG =================
rootFolder = 'D:\phd works\experiments2\datasets\3\6_dB_pump\pump\id_06\0';  % please put the source folder location here 
outRoot    = 'D:\phd works\experiments2\results\pump\6db\id_06\0';        % please put the target folder location here 


[~, labelFolder] = fileparts(rootFolder);
label = lower(labelFolder);

imgRawFolder = fullfile(outRoot,'spectrograms_raw');
imgLPFFolder = fullfile(outRoot,'spectrograms_lpf');

if ~exist(outRoot,'dir'), mkdir(outRoot); end
if ~exist(imgRawFolder,'dir'), mkdir(imgRawFolder); end
if ~exist(imgLPFFolder,'dir'), mkdir(imgLPFFolder); end

fileList = dir(fullfile(rootFolder,'*.wav'));
nFiles   = numel(fileList);
if nFiles == 0
    error('No WAV files found in: %s', rootFolder);
end

fprintf('Found %d wav files\n', nFiles);

%% ================= PARAMETERS =================
numMFCC     = 13;
numMelBands = 64;

win      = hamming(1024,'periodic');
noverlap = 512;
nfft     = 1024;

frameLength  = 1024;
frameOverlap = 512;     % overlap samples
fftLength    = 1024;
numMelFilters = 26;

pre_emph = [1 -0.97];
mfccWin  = hamming(frameLength,'periodic');
melWin   = hann(frameLength,'periodic');  % avoids deprecated warning

cmap = parula(256);

%% ================= INIT FILTERS =================
[x0, fs] = audioread(fullfile(fileList(1).folder,fileList(1).name));
x0 = mean(x0,2);

lpFilt = designfilt('lowpassiir','FilterOrder',8,...
    'PassbandFrequency',4000,'PassbandRipple',0.2,...
    'SampleRate',fs);

melFB = melFilterBankMatrix(numMelFilters,fftLength,fs);

%% ================= PREALLOC =================
[S_tmp,~,~] = spectrogram(x0,win,noverlap,nfft,fs);
nBins = numel(S_tmp);

spectroMatrixRaw = cell(nFiles,8+nBins);
spectroMatrixLPF = cell(nFiles,8+nBins);

% Pipeline features
K = 10 + 2*numMFCC + 2*numMelBands;
X_raw = zeros(nFiles,K);
X_lpf = zeros(nFiles,K);

fileCol = strings(nFiles,1);
durCol  = zeros(nFiles,1);
labCol  = repmat(string(label),nFiles,1);

headerPipeline = [ ...
 "rms_mean","rms_std","zcr_mean","zcr_std", ...
 "centroid_mean","centroid_std","bandwidth_mean","bandwidth_std", ...
 "rolloff_mean","rolloff_std", ...
 strcat("mfcc_mu_",string(1:numMFCC)), strcat("mfcc_var_",string(1:numMFCC)), ...
 strcat("logmel_mu_band_",string(1:numMelBands)), strcat("logmel_std_band_",string(1:numMelBands))];

%% ================= MAIN LOOP =================
for k = 1:nFiles
    wavName = fileList(k).name;
    fprintf('Processing %d/%d : %s\n',k,nFiles,wavName);

    baseName = regexprep(erase(wavName,{'.wav','.WAV'}),'[<>:"/\\|?*]','_');
    if isempty(baseName)
        baseName = sprintf('file_%04d', k);
    end

    [x,fs_local] = audioread(fullfile(fileList(k).folder,wavName));
    x = mean(x,2);

    % handle fs changes safely
    if fs_local~=fs
        fs = fs_local;
        lpFilt = designfilt('lowpassiir','FilterOrder',8,...
            'PassbandFrequency',4000,'PassbandRipple',0.2,...
            'SampleRate',fs);
        melFB = melFilterBankMatrix(numMelFilters,fftLength,fs);
    end

    duration = numel(x)/fs;
    x_lpf = filter(lpFilt,x);

    %% ===== Spectrograms =====
    [S_raw,F,T] = spectrogram(x,win,noverlap,nfft,fs);
    [S_lpf,~,~] = spectrogram(x_lpf,win,noverlap,nfft,fs);

    S_dB_raw = 10*log10(abs(S_raw).^2+eps);
    S_dB_lpf = 10*log10(abs(S_lpf).^2+eps);

    %% ===== Save images (RAW + LPF) =====
    outRaw = fullfile(imgRawFolder,sprintf('%04d_%s_spec_raw.png',k,baseName));
    outLPF = fullfile(imgLPFFolder,sprintf('%04d_%s_spec_lpf.png',k,baseName));

    fig=figure('Visible','off','Color','w'); imagesc(T,F,S_dB_raw); axis xy;
    xlabel('Time (s)'); ylabel('Hz');
    title(sprintf('Spectrogram RAW | %s', wavName),'Interpreter','none');
    colormap(cmap); colorbar;
    exportgraphics(fig,outRaw,'Resolution',120); close(fig);

    fig=figure('Visible','off','Color','w'); imagesc(T,F,S_dB_lpf); axis xy;
    xlabel('Time (s)'); ylabel('Hz');
    title(sprintf('Spectrogram LPF | %s', wavName),'Interpreter','none');
    colormap(cmap); colorbar;
    exportgraphics(fig,outLPF,'Resolution',120); close(fig);

    %% ===== Feature extraction =====
    frames = buffer(x,frameLength,frameOverlap,'nodelay');
    frames_lpf = buffer(x_lpf,frameLength,frameOverlap,'nodelay');

    rmsF = sqrt(mean(frames.^2,1));
    zcrF = sum(abs(diff(frames>0,1,1)),1)/(2*frameLength);

    rmsF_lpf = sqrt(mean(frames_lpf.^2,1));
    zcrF_lpf = sum(abs(diff(frames_lpf>0,1,1)),1)/(2*frameLength);

    mag = abs(S_raw); mag_lpf = abs(S_lpf);
    denom = sum(mag,1)+eps; denom_lpf = sum(mag_lpf,1)+eps;

    sc = sum(mag.*F,1)./denom;
    sc_lpf = sum(mag_lpf.*F,1)./denom_lpf;

    sb = sqrt(sum((F-sc).^2.*mag,1)./denom);
    sb_lpf = sqrt(sum((F-sc_lpf).^2.*mag_lpf,1)./denom_lpf);

    cum = cumsum(mag,1); thr=0.85*cum(end,:);
    sr = F(arrayfun(@(i)find(cum(:,i)>=thr(i),1,'first'),1:length(thr)));

    cum = cumsum(mag_lpf,1); thr=0.85*cum(end,:);
    sr_lpf = F(arrayfun(@(i)find(cum(:,i)>=thr(i),1,'first'),1:length(thr)));

    coeffs = my_mfcc_fast(x,fs,numMFCC,frameLength,frameOverlap,fftLength,pre_emph,mfccWin,melFB);
    coeffs_lpf = my_mfcc_fast(x_lpf,fs,numMFCC,frameLength,frameOverlap,fftLength,pre_emph,mfccWin,melFB);

    mfcc_mu = mean(coeffs,1);
    mfcc_var = var(coeffs,0,1);

    mfcc_mu_lpf = mean(coeffs_lpf,1);
    mfcc_var_lpf = var(coeffs_lpf,0,1);

    mel = log10(melSpectrogram(x,fs,'Window',melWin,'OverlapLength',frameOverlap,'FFTLength',fftLength,'NumBands',numMelBands)+eps);
    mel_lpf = log10(melSpectrogram(x_lpf,fs,'Window',melWin,'OverlapLength',frameOverlap,'FFTLength',fftLength,'NumBands',numMelBands)+eps);

    logmel_mu = mean(mel,2)';
    logmel_std = std(mel,0,2)';

    logmel_mu_lpf = mean(mel_lpf,2)';
    logmel_std_lpf = std(mel_lpf,0,2)';

    %% ===== Store FULL spectrogram CSV rows =====
    spectroMatrixRaw(k,:) = [{wavName,duration,mean(rmsF),mean(sc),mean(sb),mean(sr),mean(zcrF),label}, num2cell(S_dB_raw(:).')];
    spectroMatrixLPF(k,:) = [{wavName,duration,mean(rmsF_lpf),mean(sc_lpf),mean(sb_lpf),mean(sr_lpf),mean(zcrF_lpf),label}, num2cell(S_dB_lpf(:).')];

    %% ===== Store pipeline features =====
    X_raw(k,:) = [ ...
        mean(rmsF),std(rmsF), ...
        mean(zcrF),std(zcrF), ...
        mean(sc),std(sc), ...
        mean(sb),std(sb), ...
        mean(sr),std(sr), ...
        mfcc_mu, mfcc_var, ...
        logmel_mu, logmel_std];

    X_lpf(k,:) = [ ...
        mean(rmsF_lpf),std(rmsF_lpf), ...
        mean(zcrF_lpf),std(zcrF_lpf), ...
        mean(sc_lpf),std(sc_lpf), ...
        mean(sb_lpf),std(sb_lpf), ...
        mean(sr_lpf),std(sr_lpf), ...
        mfcc_mu_lpf, mfcc_var_lpf, ...
        logmel_mu_lpf, logmel_std_lpf];

    fileCol(k)=string(wavName);
    durCol(k)=duration;
end

%% ================= WRITE CSV FILES =================

% FULL spectrogram CSV headers
binHeaders = strcat("bin",string(1:nBins));
specHeaders = [{'filename','duration','rms','spectral_centroid','spectral_bandwidth','rolloff','zero_crossing_rate','label'}, cellstr(binHeaders)];

TspecRaw = cell2table(spectroMatrixRaw,'VariableNames',specHeaders);
TspecLPF = cell2table(spectroMatrixLPF,'VariableNames',specHeaders);

writetable(TspecRaw, fullfile(outRoot,'fan_spectrogram_raw_full.csv'));  %fan need to replace according to the data set name ,example pump data set --> pump_spectrogram_raw_full.csv
writetable(TspecLPF, fullfile(outRoot,'fan_spectrogram_lpf_full.csv'));  %fan need to replace according to the data set name ,example pump data set --> pump_spectrogram_lpf_full.csv

% Pipeline feature tables
Traw = array2table(X_raw,'VariableNames',cellstr(headerPipeline));
Traw = addvars(Traw,fileCol,durCol,labCol,'Before',1,'NewVariableNames',{'filename','duration','label'});

Tlpf = array2table(X_lpf,'VariableNames',cellstr(headerPipeline));
Tlpf = addvars(Tlpf,fileCol,durCol,labCol,'Before',1,'NewVariableNames',{'filename','duration','label'});

writetable(Traw, fullfile(outRoot,'fan_features_pipeline_raw.csv'));   % fan need to replace according to the data set name ,example pump data set --> pump_features_pipeline_raw.csv 
writetable(Tlpf, fullfile(outRoot,'fan_features_pipeline_lpf.csv'));   % fan need to replace according to the data set name ,example pump data set --> pump_features_pipeline_lpf.csv 

%% ================= NEW: WRITE SELECTED COLUMN CSVs =================
cols = ["filename","duration","label", ...
        "rms_mean","rms_std","zcr_mean","zcr_std", ...
        "centroid_mean","centroid_std","bandwidth_mean","bandwidth_std", ...
        "rolloff_mean","rolloff_std"];

cols = [cols, strcat("mfcc_mu_", string(1:13))];
cols = [cols, strcat("mfcc_var_", string(1:13))];
cols = [cols, strcat("logmel_mu_band_", string(1:64))];
cols = [cols, strcat("logmel_std_band_", string(1:64))];

missingRaw = setdiff(cols, string(Traw.Properties.VariableNames));
if ~isempty(missingRaw)
    error("RAW pipeline table missing columns: %s", strjoin(missingRaw, ", "));
end
missingLpf = setdiff(cols, string(Tlpf.Properties.VariableNames));
if ~isempty(missingLpf)
    error("LPF pipeline table missing columns: %s", strjoin(missingLpf, ", "));
end

writetable(Traw(:,cols), fullfile(outRoot,'fan_features_pipeline_raw_selected.csv'));     %fan need to replace according to the data set name ,example pump data set --> pump_features_pipeline_raw_selected.csv 
writetable(Tlpf(:,cols), fullfile(outRoot,'fan_features_pipeline_lpf_selected.csv'));     % fan need to replace according to the data set name ,example pump data set --> pump_features_pipeline_raw_selected.csv 

disp('✅ ALL FILES GENERATED SUCCESSFULLY');

%% ================= FUNCTIONS =================
function coeffs = my_mfcc_fast(x,fs,nc,fl,fo,fftL,pe,win,melFB)
    %#ok<INUSD>
    x = filter(pe,1,x);
    f = buffer(x,fl,fo,'nodelay');
    f = f.*win;
    p = abs(fft(f,fftL)).^2;
    p = p(1:fftL/2+1,:);
    c = dct(log(melFB*p+eps));
    coeffs = c(1:nc,:)';
end

function melFB = melFilterBankMatrix(nf,nfft,fs)
    melMax = 2595*log10(1+(fs/2)/700);
    m = linspace(0,melMax,nf+2);
    hz = 700*(10.^(m/2595)-1);
    b = floor((nfft+1)*hz/fs);

    melFB = zeros(nf,floor(nfft/2+1));
    for i=1:nf
        melFB(i,b(i)+1:b(i+1)+1) = linspace(0,1,b(i+1)-b(i)+1);
        melFB(i,b(i+1)+1:b(i+2)+1) = linspace(1,0,b(i+2)-b(i+1)+1);
    end
end


