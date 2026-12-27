% Figure 2. Rician fading, equation (5).
% Run this script in MATLAB R2020b or later. Each trial sends one T-slot block.
rng(2026,'twister')
folder = fileparts(mfilename('fullpath'));
N = 2;
snrDB = 0:2:26;
batch = 10000;
minBlocks = 1e5;  % Keep the high-SER portions of the curves smooth.
targetErrors = 500;
maxBlocks = 5e7;  % At SER = 1e-6 this gives about 50 errors on average.

data = load(fullfile(folder,'C_T4_M2_L16.mat'),'Cg16');
C = data.Cg16;
[T,M,L] = size(C);
% Stack the conjugate transposes of all candidate codewords.
D = reshape(permute(conj(C),[2 3 1]),M*L,T);

% Parallel broadside arrays. Rows index transmitters, columns receivers.
lambda = 3e8/15e9;
spacing = 2*lambda;
distance = 20;  % metres
xTx = (0:M-1)'*spacing;
xRx = (0:N-1)*spacing;
r = hypot(distance,xTx-xRx);
Hlos = lambda./(4*pi*r).*exp(-1i*2*pi*r/lambda);
Hlos = sqrt(M*N)*Hlos/norm(Hlos,'fro');  % Unit mean power per link

KdB = [-Inf 0 3 6 20];
SER = nan(numel(KdB),numel(snrDB));
errors = zeros(size(SER));
blocks = zeros(size(SER));
for b = 1:numel(KdB)
    fprintf('Rician K = %g dB\n',KdB(b))
    K = 10^(KdB(b)/10);  % -Inf dB gives the Rayleigh case.
    for s = 1:numel(snrDB)
        rho = 10^(snrDB(s)/10);
        n = 0;
        err = 0;
        while n < maxBlocks && (n < minBlocks || err < targetErrors)
            B = min(batch,maxBlocks-n);
            tx = randi(L,1,B);
            H = (randn(M,N,B) + 1i*randn(M,N,B))/sqrt(2);
            W = (randn(T,N,B) + 1i*randn(T,N,B))/sqrt(2);
            H = (sqrt(K)*Hlos + H)/sqrt(1+K);
            Y = sqrt(T/M)*pagemtimes(C(:,:,tx),H) + W/sqrt(rho);

            % Noncoherent decision: maximize ||C_l^H Y||_F^2 over l.
            Z = reshape(D*reshape(Y,T,[]),M,L,N,B);
            metric = reshape(sum(abs(Z).^2,[1 3]),L,B);
            [~,rx] = max(metric,[],1);
            err = err + nnz(rx ~= tx);
            n = n + B;
        end
        blocks(b,s) = n;
        errors(b,s) = err;
        SER(b,s) = err/n;
        % Stop once the curve is well below the displayed range.
        if err/n < 3e-7 && n >= 1e7
            break
        end
    end
end

figure('Color','w')
colors = 'krbmg';
markers = 'vo^*s';
set(gca,'YScale','log')
hold on
for b = 1:numel(KdB)
    y = SER(b,:);
    y(y==0) = NaN;  % Zero observed errors have no log coordinate.
    label = strrep(sprintf('K_r = %g dB',KdB(b)),'Inf','\infty');
    plot(snrDB,y,[colors(b) '--' markers(b)],'DisplayName',label)
end
grid on
grid minor
xlim([0 25])
ylim([1e-6 1])
xlabel('SNR (dB)')
ylabel('SER')
title('T = 4, M = N = 2, L = 16')
legend('Location','northeast')
hold off
